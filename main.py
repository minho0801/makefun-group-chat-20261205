from pathlib import Path

TITLE = 'Judge Bot & Exhibit Me'


def main():
    if not 1 <= len(TITLE) <= 140 or TITLE != TITLE.strip() or len(TITLE.splitlines()) != 1:
        raise ValueError('Expected a single nonblank title of at most 140 characters.')
    destination = Path('/output/entry.txt')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(TITLE.encode('utf-8'))


if __name__ == '__main__':
    main()
