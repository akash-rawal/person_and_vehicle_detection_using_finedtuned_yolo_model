
import os
import json
from collections import Counter

def check_coco_json(json_path, images_folder):
    """
    Check COCO-style JSON annotations for consistency
    with the actual images.
    """
    with open(json_path) as f:
        j = json.load(f)

  
    imgs = {i['id']: i for i in j['images']}
    anns = j['annotations']

    print(f"Total images in JSON: {len(imgs)}")
    print(f"Total annotations in JSON: {len(anns)}")

 
    cnt = Counter([a['category_id'] for a in anns])
    print("Per-class counts:", cnt)

    # Check if image files exist
    missing_files = []
    for img in imgs.values():
        img_path = os.path.join(images_folder, img['file_name'])
        if not os.path.exists(img_path):
            missing_files.append(img['file_name'])
    if missing_files:
        print("Missing image files:", missing_files)
    else:
        print("All image files exist.")

if __name__ == "__main__":
    
    json_path = 'Datasets/mydataset/annotations/instances_train.json'
    images_folder = 'Datasets/mydataset/images/train'

    check_coco_json(json_path, images_folder)
