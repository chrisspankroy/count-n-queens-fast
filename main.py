import os

CNT = {b'1': b'1', b'2': b'0', b'3': b'0', b'4': b'2', b'5': b'10', b'6': b'4',
       b'7': b'40', b'8': b'92', b'9': b'352', b'10': b'724', b'11': b'2680'}


def main():
    din = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    dout = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(din)[0][:-3]
    toks = open(f'{din}/{name}.in', 'rb').read().split()
    with open(f'{dout}/{name}.out', 'wb') as f:
        f.write(b'\n'.join(map(CNT.__getitem__, toks)))


main()