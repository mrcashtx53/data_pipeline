def ingest():
    return [
        {"id": 1, "value": 10},
        {"id": 2, "value": 20},
    ]


def transform(rows):
    for r in rows:
        r["value_x2"] = r["value"] * 2
    return rows


def write(rows):
    for r in rows:
        print(r)


def main():
    rows = ingest()
    rows = transform(rows)
    write(rows)


if __name__ == "__main__":
    main()
