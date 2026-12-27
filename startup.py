from pycatia import catia
import os
import re

from model import modelTheModel

baseName = "Part"
c = catia()
doc = c.documents

folder = r"C:\Users\karlo\pyCatia sandbox"
os.makedirs(folder, exist_ok=True)

pattern = re.compile(rf"^{baseName}_(\d+)\.CATPart$", re.IGNORECASE)

isOpen = False
open_doc = None
partName = None

for i in range(1, doc.count + 1):
    d = doc.item(i)
    m = pattern.match(d.name)
    if m:
        isOpen = True
        open_doc = d
        partName = d.name[:-8]
        break

if not isOpen:
    counter = 1
    while os.path.exists(os.path.join(folder, f"{baseName}_{counter}.CATPart")):
        counter += 1
    partName = f"{baseName}_{counter}"

if isOpen:
    part_document = open_doc
    c.active_document = part_document
else:
    part_document = doc.add('Part')

c.start_workbench("PartDesign")

part = part_document.part
part.part_number = partName

file_path = os.path.join(folder, f"{partName}.CATPart")
modelTheModel(part, partName)

if isOpen:
    part_document.save()
else:
    part_document.save_as(file_path)
