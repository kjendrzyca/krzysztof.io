---
title: 'Inżynieria oprogramowania z agentami AI - szkolenia i konsultacje'
createdAt: '2026-06-04'
updatedAt: '2026-12-22'
published: true
description: 'Szkolenia i konsultacje o tym, jak poukładać repo i proces pracy z agentami AI: od przygotowania zadania, przez planowanie i implementację, po testy i review.'
hideArticleFooter: true
banner: './banner.png'
bannerAlt: 'Claude Code standardizing agent work in a monorepo'
language: 'pl'
translations:
  en: 'ai-engineering-en'
---

Jak ustawić cały cykl wytwarzania oprogramowania - repo, architekturę, narzędzia, proces i organizację - tak, żeby praca z agentami była powtarzalna, bezpieczna i dawała kod, który da się utrzymać. Stopniowe przejście w stronę AI-first: od diagnozy stanu obecnego po propagację w organizacji.

Większość zespołów ma już dostęp do narzędzi AI, ale nadal pracuje ad hoc: ktoś pisze z czatem w przeglądarce, ktoś inny odpala agenta w terminalu, a nikt nie ustalił, jak robić to wspólnie, powtarzalnie i bezpiecznie. Problem rzadko leży w licencjach. Częściej chodzi o brak workflow, brak standardów w repo i duże różnice w know-how.

Prowadzę szkolenia i konsultacje, na których pokazuję, jak poukładać repo i cały proces pracy z agentami AI: od przygotowania zadania, przez planowanie i implementację, po testy i review. Punkt ciężkości to setup i proces, nie samo promptowanie. Celem jest powtarzalny i utrzymywalny engineering z AI, a nie jednorazowy vibecoding, który działa do pierwszej większej zmiany.

Podejście jest minimalistyczne: zaczynamy od najmniejszej rzeczy, która usuwa wasze wąskie gardło, i rozbudowujemy setup dopiero wtedy, gdy trafiamy na kolejny problem - bez budowania wielkiego frameworka na zapas. Człowiek zostaje odpowiedzialny za decyzje inżynierskie i za to, co trafia na produkcję.

## Dla kogo

- Zespoły inżynierskie, które używają już narzędzi AI, ale chcą przejść od "mamy licencje na narzędzia" do "mamy workflow".
- Tech leadzi, staff/principal engineerzy i EM-owie, którzy mają wdrożyć pracę z agentami w kilku zespołach.
- Firmy z branż regulowanych albo z wysokimi wymaganiami bezpieczeństwa, w których agent ma pracować pod kontrolą.
- Pojedyncze osoby i małe zespoły, które dopiero przechodzą od czatu i autouzupełniania do pracy z agentem w repo albo już tak pracują i chcą zupgradować swoje podejście.

## Czy któraś z tych sytuacji brzmi znajomo?

Przed szkoleniem pytam, co utrudnia zespołowi pracę z agentami. W odpowiedziach powtarzają się podobne sytuacje:

- **Każdy pracuje z agentami po swojemu.** Wspólnych zasad nie ma albo nie wszyscy się ich trzymają.
- **Review nie nadąża za kodem.** Pull request powstaje szybko, a jego sprawdzenie potrafi zająć pół dnia.
- **Review z agentem nie może się skończyć.** Reviewer co rundę znajduje kolejne problemy.
- **Agent nie trzyma się zakresu ani struktury projektu.** Zmienia rzeczy, o które nikt nie prosił, duplikuje istniejący kod albo wkłada zmianę w złe miejsce.
- **Plan agenta ma kilka stron.** Ktoś musi go potem przeczytać i poprawić.
- **Nie wiadomo, co zapisać dla agenta i gdzie.** Co wpisać do `AGENTS.md`, co zasługuje na skilla, a co agent znajdzie sam w kodzie.
- **Jedno zadanie wymaga zmian w kilku repo albo mikroserwisach.** Bywa, że kończy się na osobnej implementacji w każdym z nich.
- **Trudno dobrać modele i subskrypcje.** Łatwo przepalić tokeny albo dobić do limitu.

Każdą z tych sytuacji omawiam w programie poniżej.

## Program

Program składa się z czterech bloków. Kolejność i wagę tematów dopasowuję do waszego stacku, doświadczenia i problemów, które zgłosicie przed szkoleniem.

### 1. Repozytorium i środowisko pracy z agentami

Co agent powinien wiedzieć o projekcie i gdzie to zapisać, żeby nie tłumaczyć tego samego przy każdym zadaniu.

- Stan obecny i diagnoza: jak wygląda dojrzały setup pracy z agentami AI w 2026 i czym różni się vibecoding od craftowego engineeringu z AI. Ustalamy wasz aktualny poziom dojrzałości (od czatu w przeglądarce, przez agenta w IDE i terminalu, po subagentów i agentów w chmurze), żeby reszta programu miała punkt odniesienia.
- Modele, narzędzia, reasoning effort, koszty i niezależność od dostawcy: jawny wybór modelu zamiast trybu "auto", subskrypcja a rozliczenie za tokeny, instrukcje i skille, które da się przenieść między narzędziami.
- Przygotowanie repozytorium: mały `AGENTS.md` jako mapa repo i miejsce na twarde zasady oraz dokumentacja, do której agent sięga wtedy, gdy jej potrzebuje.
- Kontekst, pamięć sesji i subagenci: długie sesje, skracanie kontekstu (compaction) i przekazywanie pracy między sesjami.
- Skille, CLI i MCP: kiedy skill, a kiedy zwykły plik Markdown.
- Uprawnienia i bezpieczeństwo: sandbox i reguły allow/ask/deny, dostęp do sekretów i danych produkcyjnych, granice zapisu (np. tylko draft PR, bez merge'a przez agenta), prompt injection z ticketów, dokumentów i MCP, odczyt logów i bazy bez prawa zapisu.

### 2. Od wymagań do implementacji

Agent, który zna projekt, nadal może poprawnie wykonać źle zrozumiane zadanie. Dlatego dużo pracy przesuwam na początek: ustalenia, plan i jego review.

- Specyfikacja, kryteria akceptacji i zakres zadania: jak z niepełnego ticketa dojść do opisu, z którym agent może ruszyć, i jak agent dopytuje o brakujące decyzje, zanim zacznie pisać kod (grilling).
- Architektura, granice modułów i kontrakty oraz zasady egzekwowane automatycznie przez typy, linter, testy i CI.
- Planowanie: krótki plan do małych zadań, a do większych i ryzykownych plan zapisany w pliku, z którego nowa sesja może kontynuować pracę.
- Review planu przez człowieka i niezależnego agenta, zanim powstanie kod.
- Implementacja na podstawie planu, w małych etapach, z których każdy da się sprawdzić.
- Praca z istniejącym kodem, refaktoryzacja i wykorzystanie design systemów.

### 3. Testy, review i jakość

Kiedy agent pisze kod, implementacja przyspiesza, a kolejka przenosi się do review i QA. Jedno review na końcu nie wystarcza, więc kontrolę rozkładam na kilka warstw i zaczynam ją wcześniej.

- Strategie testów, automatyzacja przeglądarki i weryfikacja działania: agent dostarcza dowód, że zmiana działa, np. wynik testu, zrzut z przeglądarki albo wywołanie API.
- Lokalne review niezależnym agentem przed pull requestem i ocena uwag: które przyjąć, które odrzucić i kiedy przerwać pętlę poprawek.
- Pull request i wyjaśnienie zmian: opis, który daje reviewerowi mapę zmiany i wskazuje miejsca wymagające uwagi człowieka.
- Review boty i kontrole w CI: gdzie pomagają, a gdzie nie.
- Wdrożenie, obserwowalność i rollback.

### 4. Praca równoległa i proces w zespole

Kiedy proces działa dla jednej zmiany, przenosimy go na kilka sesji, kilka repo i cały zespół.

- Worktree i izolacja środowisk: porty, bazy danych, dane testowe i sprzątanie po zadaniu.
- Multi-repo, mikroserwisy i zależności między projektami: jak dać agentowi kontekst kilku usług i przeprowadzić jedną zmianę przez kilka repo.
- Koordynacja pracy wielu agentów: osobne sesje, subagenci i koszt przełączania kontekstu po stronie człowieka.
- Poprawianie dokumentacji, instrukcji, skilli i procesu na podstawie błędów agenta.
- Wspólne zasady pracy i odpowiedzialność w zespole: kto utrzymuje instrukcje i skille, co ustalamy wspólnie, a co zostaje w zespołach.
- Metryki jakości oraz porównywanie modeli i sposobów pracy na własnych zadaniach.
- Stopniowe wdrażanie pracy z agentami i antywzorce: jeden gigantyczny plik instrukcji, puste foldery docs "na przyszłość", ciężki zestaw polityk bez pilotaży i danych.
- Rozszerzanie praktyk na kolejne zespoły (opcjonalnie).
- Plan pierwszych kroków po szkoleniu.

## Jak wygląda szkolenie

- Przed szkoleniem zbieram potrzeby uczestników w rozmowie albo ankiecie. Pytam o projekty, narzędzia i problemy, które powtarzały się w ostatnich tygodniach, i na tej podstawie dobieram zakres oraz kolejność tematów.
- Łączę wyjaśnienia z pokazami na repo i ćwiczeniami. Uczestnicy pracują na własnych repozytoriach albo na przygotowanej aplikacji.
- Materiały i ćwiczenia działają z Codexem, Claude Code i GitHub Copilot CLI. Instrukcje i skille piszę tak, żeby dało się je przenieść między narzędziami.
- Zakładam, że doświadczenia uczestników mogą być inne niż moje, i zachęcam do pytań oraz przykładów z własnej pracy. Nie bez powodu "to zależy" jest jedną z najpopularniejszych fraz w naszej branży, a przykłady uczestników pomagają ustalić, od czego zależy to w ich sytuacji. Więcej o tym podejściu piszę we wpisie [Jak rozmawiam o doświadczeniach](/jak-rozmawiam-o-doswiadczeniach/).

## Formy współpracy

Każda firma jest na innym poziomie i ma inne problemy, więc najpierw sprawdzamy, co już działa i czego faktycznie brakuje. Od tego zależy forma:

- **Szkolenie dla zespołu** - zdalnie lub na miejscu. Jeden pełny dzień albo kilka krótszych sesji, np. cztery dni po cztery godziny.
- **Deep-dive** - dwa lub trzy wybrane tematy z programu, np. review i jakość albo praca w wielu repo.
- **Follow-up po szkoleniu** - po około dwóch tygodniach samodzielnej pracy. Agendę budujemy z tematów i problemów, z którymi przyjdą uczestnicy.
- **Konsultacje i wsparcie przy wdrażaniu** - praca na waszym repo i waszych zadaniach: konsultacje 1:1, office hours, wspólne sesje przy kodzie. Mogę też pomóc ułożyć plan wdrożenia: co zrobić w pierwsze 2-4 tygodnie, co w kolejne 2-3 miesiące, czego jeszcze nie ruszać, kto za co odpowiada i po czym poznać, czy rozszerzać pracę z agentami na kolejne zespoły, czy się zatrzymać. Standardy, wyjątki i ich utrzymanie zostają po waszej stronie.
- **Konsultacje i mentoring dla pojedynczych osób** - jedna sesja na konkretny temat albo seria spotkań przy własnym projekcie.

Zakres, długość i wycenę ustalam po krótkiej rozmowie, kiedy znam wielkość zespołu, stack i cele.

## Co zostaje po szkoleniu

- Repozytorium z materiałami: podsumowanie każdego tematu, instrukcje ćwiczeń, które można dokończyć samodzielnie, szablony (np. przykłady uprawnień i setup worktree) oraz linki do źródeł.
- Wsparcie mailowe przez ustalony czas po szkoleniu. Uczestnicy mogą pisać do mnie z pytaniami i konkretnymi przypadkami, a w razie potrzeby robimy krótki call.

Jeśli pracujecie na własnym repo, po szkoleniu macie pierwszą wersję instrukcji i sposobu pracy, czyli punkt wyjścia do dalszych poprawek. U siebie na początku uważnie sprawdzam pracę agenta i poprawiam instrukcje po jego pomyłkach, a więcej samodzielności daję mu stopniowo, z kolejnymi zadaniami.

## Skąd to wiem

Na co dzień pracuję jako software engineer przy produkcie AI. Najwięcej czasu poświęcam temu, jak poukładać pracę z agentami AI w dużym, istniejącym repo, żeby agent w powtarzalny sposób dowoził wysokiej jakości kod. Od 2012 roku pracowałem w startupach i wieloletnim legacy - m.in. jako programista, architekt i lider techniczny.

Materiały biorę z tego, jak sam pracuję z agentami i jakie problemy rozwiązuję na co dzień. Buduję też własne narzędzia do tej pracy i część z nich udostępniam publicznie:

- [repo-harness](https://github.com/kjendrzyca/repo-harness) - skille do przygotowania repo pod agentów: pierwsze instrukcje i ich audyt, szablon planu do większych zadań, lokalne review oraz wyjaśnianie zmian z pull requesta.
- [public-skills](https://github.com/kjendrzyca/public-skills) - inne skille, których używam, m.in. do przekazywania pracy między sesjami i do wyjaśniania systemu na diagramach.
- [multi-repo-demo](https://github.com/kjendrzyca/multi-repo-demo) - przykład pracy na kilku repo naraz: osobne worktree, skrypty setupu i izolacja środowisk.

Mam za sobą szkolenia dla zespołu platformowego, kilkuosobowego zespołu deweloperskiego i grupy programistów z dużej organizacji pracującej na mikroserwisach, a także konsultacje 1:1.

## Następny krok

Jeśli to brzmi sensownie, odezwij się do mnie na [Instagramie](https://instagram.com/kjendrzyca/), [LinkedInie](https://www.linkedin.com/in/kjendrzyca/) albo mailowo: [kontakt@krzysztof.io](mailto:kontakt@krzysztof.io). Wystarczy krótko opisać zespół, stack i największy problem z używaniem agentów AI.

Jeśli temat będzie pasował, umówimy krótki call (30-45 min): zmapujemy wasz setup i cele. Na tej podstawie wracam z propozycją - zakres, format, timeline i wycena.
