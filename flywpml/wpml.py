import xml.etree.ElementTree as ET


def ns_prefix(ns_name):
    return lambda tag: f'{{{ns_name}}}{tag}'


def wp_to_wpml(wp, fname):
    kml_ns = 'http://www.opengis.net/kml/2.2'
    kml = ns_prefix(kml_ns)
    wpml_ns = 'http://www.dji.com/wpmz/1.0.2'
    wpml = ns_prefix(wpml_ns)
    root = ET.Element('kml')
    ET.register_namespace('', kml_ns)
    ET.register_namespace('wpml', wpml_ns)

    document = ET.SubElement(root, kml('Document'))

    tree = ET.ElementTree(root)
    ET.indent(tree)
    tree.write(f'{fname}.wpml', encoding='UTF-8', xml_declaration=True)

    print(f'Waypoint has been saved to {fname}.wpml')
