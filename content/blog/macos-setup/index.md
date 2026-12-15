---
title: 'Mój setup macOS'
createdAt: '2026-04-11'
updatedAt: '2026-12-15'
published: true
description: 'Żyjąca dokumentacja mojego setupu macOS i rozwiązania, które sprawdzają się w codziennej pracy.'
---

**Stan:** `Szkic`. To jest zalążek większego wpisu o moim setupie macOS. Będę go rozbudowywał iteracyjnie.

## Manager okien

👷‍♂️ Work in progress.

## Pasek menu

Gdy używam MacBooka na wbudowanym ekranie z notchem, a nie na zewnętrznym monitorze, to przy większej liczbie ikonek część z nich po prostu znika za notchem.

macOS nie daje niestety sensownego ([żadnego?](https://discussions.apple.com/thread/255568709?sortBy=rank)) wbudowanego narzędzia do zarządzania tym miejscem (ciekawi mnie, jakie oficjalne rozwiązanie sugerują inżynieży Apple'a).

Istnieją rozwiązania 3rd-party:

- [Bartender](https://www.macbartender.com/) -> najpopularniejsze, ale płatne. Licencja dająca lifetime update'y kosztuje ponad 200 zł (kwiecień 2026).
- [Ice](https://github.com/jordanbaird/Ice) -> alternatywa open source, która robi 80% roboty za free. Ostatni stabilny release wyszedł w październiku 2024.
- [Thaw](https://github.com/thaw-app/Thaw) -> fork Ice, też open source i za darmo, ale cały czas rozwijany.

Wcześniej korzystałem z Ice, ale nie jest już rozwijany, więc przesiadłem się na Thaw.

Thaw ma import ustawień z Ice, ale w wersji `2.1.0` ten krok mi się nie pokazał, więc ustawienia przeniosłem ręcznie.

Thaw 3 wymaga już macOS 27. Na Tahoe zostaję przy Thaw 2 (`brew install thaw-app/tap/thaw@2`).

Setup jest prosty:

- włączyłem `Use Thaw Bar`, żeby ukryte ikonki wysuwały się w osobnym pasku pod menu barem,
- mniej ważne rzeczy przeniosłem do sekcji `Hidden`,
- zostawiłem pokazywanie ukrytych ikonek po kliknięciu i scrollu,
- włączyłem automatyczne chowanie.

Efekt końcowy:

![Ikonki po ogarnięciu](./menu-bar-thaw.png)

`Layout`:

![Układ ikon w Thaw](./thaw-layout.png)
