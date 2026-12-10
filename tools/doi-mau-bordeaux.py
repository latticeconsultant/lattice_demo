#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đổi màu nhấn LATTICE từ đỏ cam (#EC3013) sang BORDEAUX (anh chốt 10/12/2026).

    python3 tools/doi-mau-bordeaux.py <tệp> [<tệp> …]

Đổi theo bảng bậc màu một-đổi-một, nên mọi chỗ dùng cùng một bậc vẫn khớp nhau:
bậc nhạt (nền thẻ, viền) → hồng rượu nhạt; bậc giữa (chữ nhấn trên nền tối) → bordeaux sáng
đủ tương phản; bậc chính (nút, logo, đường nhấn) → bordeaux #7B1E30; bậc sẫm → rượu chín.
Không đụng ảnh chụp (quả cầu trong ảnh hero là ảnh).
"""
import re
import sys

BANG = {
    # bậc chính & phụ
    'ec3013': '7b1e30', 'e15b47': '9e3446',
    # thang sáng (chế độ ngày)
    'fff2ef': 'fbf1f2', 'ffe0d9': 'f5dde1', 'ffe0da': 'f5dde1', 'ffc4b8': 'e9bcc4', 'ffc4b9': 'e9bcc4',
    'ff9783': 'd58d9a', 'ff9784': 'd58d9a', 'ff563c': 'c2566a', 'ef6853': 'b85868',
    'dd2b0f': '8e2539', 'c94b39': '94384a', 'ae1800': '6a1626', '9e3526': '742a38',
    '7c1405': '521020', '71261b': '54202b', '4d170e': '36101a', '471d16': '34161c',
    # thang tối (chế độ đêm)
    '2e1510': '23121a', '2e1611': '24141b', 'c02a12': '9a3044', 'ff8a73': 'd98c99',
    'ff8672': 'd88e9b', 'ffa594': 'e5aab4',
    # màu lẻ dùng rải rác
    'e84a30': '8e2539', 'd32a0f': '8e2539', 'f2b27d': 'd98c99',
    # các biến thể đỏ riêng của từng trang
    'ff3b1f': 'c8637a', 'ff6a50': 'cf6e81', 'ff6a52': 'cf6e81', 'd9230b': '8e2539', '8e1507': '5a1322', 'b51b08': '7b1e30',
    'ff7a63': 'd98c99', 'ff8a75': 'd98c99', 'ff8b72': 'd98c99', 'ff5a3c': 'c8637a', 'c9260e': '8e2539', 'c02a10': '9a3044',
    'b3200a': '8e2539', 'f0472b': '9e3446', 'fbe3de': 'f6e1e5', '3a1a14': '341820',
}
MAU = re.compile(r'#(' + '|'.join(BANG) + r')\b', re.I)


def doi(s):
    def thay(m):
        cu = m.group(1)
        moi = BANG[cu.lower()]
        return '#' + (moi.upper() if cu.isupper() else moi)
    return MAU.subn(thay, s)


if __name__ == '__main__':
    tong = 0
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read()
        s2, n = doi(s)
        if n:
            open(p, 'w', encoding='utf-8').write(s2)
        tong += n
        print('%5d  %s' % (n, p))
    print('Tổng: %d chỗ' % tong)
