import csv

def update_bin_level(bin_id, new_level):
    rows = []
    with open('data/bins.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['bin_id'] == bin_id:
                row['level'] = str(new_level)
            rows.append(row)
    with open('data/bins.csv', 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['bin_id', 'location', 'level'])
        writer.writeheader()
        writer.writerows(rows)
    print(f"{bin_id} updated to {new_level}%")

# Example usage:
update_bin_level('Bin-02', 85)
