"""EPDK documented SOAP operations 72 (petrol) and 54 (LPG), HTTPS."""
from datetime import datetime
import xml.etree.ElementTree as ET
from common import clean, norm, row

NAMESPACE = 'http://genel.service.ws.epvys.g222.tubitak.gov.tr/'
SOAP = 'http://schemas.xmlsoap.org/soap/envelope/'
PROVINCES = [i for i in range(1, 82) if i != 34] + [341, 342]


def payload(number, params):
    root = ET.Element(f'{{{SOAP}}}Envelope')
    body = ET.SubElement(root, f'{{{SOAP}}}Body')
    operation = ET.SubElement(body, f'{{{NAMESPACE}}}genelSorgu')
    ET.SubElement(operation, 'sorguNo').text = str(number)
    for value in params:
        ET.SubElement(operation, 'parametreler').text = str(value)
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)


def unwrap(raw):
    if b'<!DOCTYPE' in raw.upper() or b'<!ENTITY' in raw.upper():
        raise ValueError('EPDK yanıtında beklenmeyen XML bildirimi')
    root = ET.fromstring(raw)
    fault = next((n for n in root.iter() if n.tag.split('}')[-1] == 'faultstring'), None)
    if fault is not None:
        raise ValueError(f'EPDK: {fault.text}')
    result = next((n.text for n in root.iter() if n.tag.split('}')[-1] == 'return'), None)
    if not result:
        raise ValueError('EPDK boş yanıt verdi')
    if '<!DOCTYPE' in result.upper() or '<!ENTITY' in result.upper():
        raise ValueError('EPDK iç XML bildirimi reddedildi')
    return ET.fromstring(result)


def call(client, service, number, params):
    response = client.request('POST', 'https://lisansws.epdk.gov.tr/services/'+service,
                              data=payload(number, params),
                              headers={'Content-Type': 'text/xml; charset=utf-8', 'SOAPAction': 'genelSorgu'})
    return unwrap(response.content)


def parse_petrol(root, day, max_age_days=0):
    rows, stale = [], 0
    for item in root.iter('PetrolPiyasasiIllereGoreAkaryakitFiyatlari'):
        fuel = clean(item.findtext('YakitTipi'))
        kind = 'gasoline' if 'benzin' in norm(fuel) else 'diesel' if 'motorin' in norm(fuel) else None
        if kind is None:
            continue
        date = datetime.fromisoformat(clean(item.findtext('Tarih'))).date()
        age = (day - date).days
        if age < 0:
            raise ValueError('EPDK gelecekteki tarih döndürdü')
        if age > max_age_days:
            stale += 1
            continue
        city, brand = clean(item.findtext('Il')), clean(item.findtext('FirmaMarkasi'))
        if not city or not brand:
            raise ValueError('EPDK il/firma kimliği eksik')
        rows.append(row(f'EPDK | {city} | {brand} | {fuel} | TL/litre | kaynak tarihi: {date}',
                        item.findtext('Fiyat'), kind, decimal='dot'))
    return rows, stale


def parse_lpg(root, province, day):
    # The documented 54 query is date-specific. Bottled/bulk LPG are outside transport.
    rows = []
    for item in root.iter('Row'):
        if norm(item.findtext('c1')) != 'otogaz':
            continue
        brand = clean(item.findtext('c2'))
        if not brand:
            raise ValueError('EPDK LPG firma adı eksik')
        rows.append(row(f'EPDK | il kodu {province} | {brand} | Otogaz | TL/litre | sorgu tarihi: {day}',
                        item.findtext('c3'), 'lpg', decimal='dot'))
    return rows


def collect(client, source, day, provinces=None, max_age_days=0):
    rows, problems = [], []
    for province in provinces or PROVINCES:
        if province not in PROVINCES:
            raise ValueError('EPDK il kodu geçersiz; İstanbul için 341 veya 342 kullanın')
        try:
            if source == 'EPDKPetrol':
                root = call(client, 'bildirimPetrolAkaryakitFiyatlari', 72, [province])
                result, stale = parse_petrol(root, day, max_age_days)
                if stale:
                    print(f'EPDK il {province}: {stale} eski kayıt dışlandı')
                present = {r['sub_category_number'] for r in result}
                if result and not {722101, 722201}.issubset(present):
                    problems.append(f'il {province}: benzin/motorinden biri istenen kaynak tarihinde yok')
            else:
                root = call(client, 'bildirimLPGTarife', 54, [day.strftime('%d/%m/%Y'), province])
                result = parse_lpg(root, province, day)
            if not result:
                raise ValueError('İstenen gün/kapsam için fiyat yok')
            rows.extend(result)
        except (ValueError, OSError, ET.ParseError) as e:
            problems.append(f'il {province}: {e}')
    return rows, problems
