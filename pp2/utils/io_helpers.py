import json, csv
def save_json(path, data):
    with open(path,'w',encoding='utf-8') as f:
        json.dump(data, f, indent=2)
def load_json(path):
    with open(path,'r',encoding='utf-8') as f:
        return json.load(f)
def save_csv(path, rows, headers=None):
    with open(path,'w',newline='',encoding='utf-8') as f:
        w = csv.writer(f)
        if headers:
            w.writerow(headers)
        w.writerows(rows)
