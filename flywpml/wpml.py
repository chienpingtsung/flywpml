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

    mission_config = ET.SubElement(document, wpml('missionConfig'))
    ET.SubElement(mission_config, wpml('flyToWaylineMode')).text = 'safely'
    ET.SubElement(mission_config, wpml('finishAction')).text = 'goHome'
    ET.SubElement(mission_config, wpml('exitOnRCLost')).text = 'goContinue'
    ET.SubElement(mission_config, wpml('executeRCLostAction')).text = 'goBack'
    ET.SubElement(mission_config, wpml('takeOffSecurityHeight')).text = '30'
    ET.SubElement(mission_config, wpml('globalTransitionalSpeed')).text = '10'
    drone_info = ET.SubElement(mission_config, wpml('droneInfo'))
    ET.SubElement(drone_info, wpml('droneEnumValue')).text = '60'
    ET.SubElement(drone_info, wpml('droneSubEnumValue')).text = '0'
    # payload_info = ET.SubElement(mission_config, wpml('payloadInfo'))
    # ET.SubElement(payload_info, wpml('payloadEnumValue')).text = None
    # ET.SubElement(payload_info, wpml('payloadPositionIndex')).text = None

    folder = ET.SubElement(document, kml('Folder'))
    ET.SubElement(folder, wpml('templateId')).text = '0'
    ET.SubElement(folder, wpml('executeHeightMode')).text = 'relativeToStartPoint'
    ET.SubElement(folder, wpml('waylineId')).text = '0'
    ET.SubElement(folder, wpml('autoFlightSpeed')).text = '10'

    for idx, wpoint in enumerate(wp):
        placemark = ET.SubElement(folder, kml('Placemark'))

        point = ET.SubElement(placemark, kml('Point'))
        ET.SubElement(point, kml('coordinates')).text = f'{wpoint['long']},{wpoint['lat']}'
        ET.SubElement(placemark, wpml('index')).text = f'{idx}'
        ET.SubElement(placemark, wpml('executeHeight')).text = f'{wpoint["height"]}'
        ET.SubElement(placemark, wpml('waypointSpeed')).text = '7'
        heading = ET.SubElement(placemark, wpml('waypointHeadingParam'))
        ET.SubElement(heading, wpml('waypointHeadingMode')).text = 'smoothTransition'
        ET.SubElement(heading, wpml('waypointHeadingAngle')).text = f'{wpoint['heading']}'
        ET.SubElement(heading, wpml('waypointHeadingPathMode')).text = 'followBadArc'
        turn = ET.SubElement(placemark, wpml('waypointTurnParam'))
        ET.SubElement(turn, wpml('waypointTurnParam')).text = 'toPointAndStopWithContinuityCurvature'

        act_grp = ET.SubElement(placemark, wpml('actionGroup'))
        ET.SubElement(act_grp, wpml('actionGroupId')).text = f'{idx}'
        ET.SubElement(act_grp, wpml('actionGroupStartIndex')).text = f'{idx}'
        ET.SubElement(act_grp, wpml('actionGroupEndIndex')).text = f'{idx}'
        ET.SubElement(act_grp, wpml('actionGroupMode')).text = 'sequence'
        trigger = ET.SubElement(act_grp, wpml('actionTrigger'))
        ET.SubElement(trigger, wpml('actionTriggerType')).text = 'betweenAdjacentPoints'

        action = ET.SubElement(act_grp, wpml('action'))
        ET.SubElement(action, wpml('actionId')).text = '0'
        ET.SubElement(action, wpml('actionActuatorFunc')).text = 'gimbalEvenlyRotate'
        param = ET.SubElement(action, wpml('actionActuatorFuncParam'))
        ET.SubElement(param, wpml('gimbalPitchRotateAngle')).text = f'{wpoint['pitch']}'
        ET.SubElement(param, wpml('payloadPositionIndex')).text = '0'

        action = ET.SubElement(act_grp, wpml('action'))
        ET.SubElement(action, wpml('actionId')).text = '1'
        ET.SubElement(action, wpml('actionActuatorFunc')).text = 'takePhoto'
        param = ET.SubElement(action, wpml('actionActuatorFuncParam'))
        ET.SubElement(param, wpml('fileSuffix')).text = f'wp{idx:04d}'
        ET.SubElement(param, wpml('payloadPositionIndex')).text = '0'

    tree = ET.ElementTree(root)
    ET.indent(tree)
    tree.write(f'{fname}.wpml', encoding='UTF-8', xml_declaration=True)

    print(f'Waypoint has been saved to {fname}.wpml')
