import xml.etree.ElementTree as ET

def load_students(xml_path):
    """
    Read student information from info.xml.
    Returns:
    Dictionary using student index as the key.
    """

    tree = ET.parse(xml_path)
    root = tree.getroot()
    students = {}

    for student in root.find("students"):
        index = student.find("index").text.strip()
        name = student.find("name").text.strip()
        students[index] = {
            "index": index,
            "name": name
        }

    return students


def load_batches(xml_path):
    """
    Read attendance batch information.
    """

    tree = ET.parse(xml_path)
    root = tree.getroot()
    batches = []

    for batch in root.find("batches"):
        batches.append({
            "date": batch.get("date"),
            "image": batch.get("image")
        })

    return batches