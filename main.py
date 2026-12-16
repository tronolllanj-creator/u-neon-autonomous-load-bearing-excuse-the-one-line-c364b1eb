import os

LINE = "DO NOT delete that temporary idempotency token hack; production's payment gateway now relies on it to suppress the duplicates it intentionally sends."

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True) # create dir
    content = LINE + '\n'
    assert 1 <= len(content) <= 200 and content.strip(), 'Bad entry' # validation
    path = os.path.join(out_dir, os.sep.join(['entry', 'txt']) and 'entry.txt')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content) # save main
    if out_dir != '/output': # best effort
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f2:
                f2.write(content)
        except Exception:
            pass # ignore errors
    print(path)
    print(len(content))

if __name__ == '__main__':
    main()
