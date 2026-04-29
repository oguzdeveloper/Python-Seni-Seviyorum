# -*- coding: utf-8 -*-
"""
Seni Seviyorum
--------------
1'den baslayip sonsuza kadar hizlica sayar ve her satirda
"Seni seviyorum" yazar.

Durdurmak icin: CTRL + C
"""

import sys
import time

# Yazilacak mesaj. Degistirmek istersen bu satiri duzenle.
MESAJ = "Seni seviyorum"

# Her sayim arasindaki bekleme suresi (saniye).
# 0 yaparsan maksimum hizda calisir. Ornek: 0.05
GECIKME = 0.0


def main() -> None:
    sayac = 1
    try:
        while True:
            # print yerine sys.stdout.write daha hizli calisir.
            sys.stdout.write(f"{sayac} {MESAJ}\n")
            if GECIKME > 0:
                sys.stdout.flush()
                time.sleep(GECIKME)
            sayac += 1
    except KeyboardInterrupt:
        sys.stdout.flush()
        print("\nKapatildi. Seni hep sevecegim <3")
        sys.exit(0)


if __name__ == "__main__":
    main()
