import os
import xml.etree.ElementTree as ET

# YOUR PATHS (no need to change now)
images_folder = r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_raw\images"
xml_folder = r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_raw\annotations"
output_folder = r"C:\Users\Mayank\Desktop\ALPR_Project\dataset_yolo\labels_all"

# Create output folder if missing
os.makedirs(output_folder, exist_ok=True)

def convert_annotation(xml_file, output_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    size = root.find('size')
    img_w = int(size.find('width').text)
    img_h = int(size.find('height').text)

    yolo_data = []

    for obj in root.findall('object'):
        label = obj.find('name').text.lower()

        # Force class name to "license_plate" with ID = 0
        class_id = 0

        bbox = obj.find('bndbox')
        xmin = float(bbox.find('xmin').text)
        ymin = float(bbox.find('ymin').text)
        xmax = float(bbox.find('xmax').text)
        ymax = float(bbox.find('ymax').text)

        # Convert to YOLO format
        x_center = (xmin + xmax) / 2.0 / img_w
        y_center = (ymin + ymax) / 2.0 / img_h
        width = (xmax - xmin) / img_w
        height = (ymax - ymin) / img_h

        yolo_data.append(f"{class_id} {x_center} {y_center} {width} {height}")

    with open(output_file, "w") as f:
        f.write("\n".join(yolo_data))


# LOOP THROUGH ALL XML FILES
for xml_name in os.listdir(xml_folder):
    if xml_name.endswith(".xml"):
        xml_path = os.path.join(xml_folder, xml_name)

        txt_name = xml_name.replace(".xml", ".txt")
        output_path = os.path.join(output_folder, txt_name)

        convert_annotation(xml_path, output_path)

print("\nConversion completed!")
print("YOLO labels saved in:", output_folder)
