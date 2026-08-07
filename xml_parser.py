import xml.etree.ElementTree as ET


def load_students(xml_path):
    """
    Load student information from an XML file.

    Returns:
        A list of dictionaries containing:
        - index
        - name
    """

    tree = ET.parse(xml_path)
    root = tree.getroot()

    students = []

    for student in root.findall("student"):

        index_element = student.find("index")
        name_element = student.find("name")

        if index_element is None or name_element is None:
            continue

        student_index = index_element.text.strip()
        student_name = name_element.text.strip()

        students.append({
            "index": student_index,
            "name": student_name
        })

    return students