# SVG-промт: визуальный интерфейс покерного приложения

## Назначение

Этот документ описывает как должен выглядеть каждый визуальный элемент интерфейса покерного приложения. Используется как референс при разработке UI на PyQt6 или в вебе (HTML/CSS). Все размеры указаны для окна 1280×800 пикселей.

---

## Общая цветовая схема

```
Фон приложения:      #1a1a2e  (тёмно-синий, почти чёрный)
Сукно стола:         #1e4d1a  (тёмно-зелёный)
Окантовка стола:     #3d2008  (тёмное дерево)
Внутренняя линия:    #2d6b27  (зелёный контур)
Панели/сайдбары:     #12122080 (полупрозрачный тёмный)
Золотые акценты:     #d4af37  (банк, активные элементы)
Текст основной:      #ffffff
Текст второстепенный:#a0a0b0
Текст приглушённый:  #555566
Граница панелей:     #ffffff15
Активная рамка:      #d4af37  (пульсирует)
Рамка олл-ин:        #cc2222
Рамка победителя:    #4ade80
Сфолдивший игрок:    opacity 0.4
```

---

## SVG-схема: общая раскладка окна

```svg
<svg viewBox="0 0 1280 800" xmlns="http://www.w3.org/2000/svg">

  <!-- Фон приложения -->
  <rect width="1280" height="800" fill="#1a1a2e"/>

  <!-- Верхняя панель -->
  <rect x="10" y="10" width="1260" height="36" rx="8" fill="#12122080" stroke="#ffffff15" stroke-width="0.5"/>
  <text x="24" y="33" font-size="13" fill="#a0a0b0">♠ Poker AI — Кэш 2/5</text>
  <text x="580" y="33" font-size="12" fill="#a0a0b0">Раздача #47</text>
  <text x="1100" y="33" font-size="12" fill="#4ade80">+680</text>
  <text x="1200" y="33" font-size="12" fill="#555566">⚙</text>

  <!-- Левая панель — советник (x:10, y:54, w:190, h:630) -->
  <rect x="10" y="54" width="190" height="630" rx="8" fill="#12122080" stroke="#ffffff15" stroke-width="0.5"/>

  <!-- Правая панель — лог (x:1080, y:54, w:190, h:630) -->
  <rect x="1080" y="54" width="190" height="630" rx="8" fill="#12122080" stroke="#ffffff15" stroke-width="0.5"/>

  <!-- Центр — стол + карты игрока + панель действий -->
  <!-- занимает x:210 y:54 w:860 h:630 -->

</svg>
```

---

## SVG-схема: покерный стол (овал)

Стол расположен по центру окна. Овальная форма с тремя слоями.

```svg
<!-- Внешняя окантовка — дерево -->
<ellipse cx="640" cy="360" rx="420" ry="240"
  fill="#3d2008" stroke="#5c3d1e" stroke-width="2"/>

<!-- Сукно стола -->
<ellipse cx="640" cy="360" rx="400" ry="222"
  fill="#1e4d1a"/>

<!-- Внутренняя декоративная линия -->
<ellipse cx="640" cy="360" rx="385" ry="208"
  fill="none" stroke="#2d6b27" stroke-width="1"/>

<!-- Общие карты — 5 штук по центру стола -->
<!-- Флоп (3 карты открыты) + Тёрн + Ривер (рубашки) -->

<!-- Карта 1: K♦ (открытая, красная) -->
<rect x="510" y="330" width="40" height="58" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="515" y="346" font-size="12" font-weight="500" fill="#c0392b">K</text>
<text x="515" y="358" font-size="11" fill="#c0392b">♦</text>

<!-- Карта 2: 7♠ (открытая, чёрная) -->
<rect x="558" y="330" width="40" height="58" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="563" y="346" font-size="12" font-weight="500" fill="#1a1a2e">7</text>
<text x="563" y="358" font-size="11" fill="#1a1a2e">♠</text>

<!-- Карта 3: 2♥ (открытая, красная) -->
<rect x="606" y="330" width="40" height="58" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="611" y="346" font-size="12" font-weight="500" fill="#c0392b">2</text>
<text x="611" y="358" font-size="11" fill="#c0392b">♥</text>

<!-- Карта 4: Тёрн 9♣ (открытая) -->
<rect x="654" y="330" width="40" height="58" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="659" y="346" font-size="12" font-weight="500" fill="#1a1a2e">9</text>
<text x="659" y="358" font-size="11" fill="#1a1a2e">♣</text>

<!-- Карта 5: Ривер (рубашка — ещё не открыта) -->
<rect x="702" y="330" width="40" height="58" rx="4"
  fill="#1a3a6e" stroke="#2255aa" stroke-width="0.5"/>
<rect x="708" y="336" width="28" height="46" rx="2"
  fill="none" stroke="#2255aa80" stroke-width="0.5"/>

<!-- Банк по центру -->
<text x="640" y="420" text-anchor="middle"
  font-size="15" font-weight="500" fill="#d4af37">Банк: 1 240</text>
<text x="640" y="438" text-anchor="middle"
  font-size="11" fill="#888888">+ сайд-пот 340</text>
```

---

## SVG-схема: блок игрока (общий шаблон)

Каждый из 6 игроков отображается одинаковым блоком. Размер блока примерно 110×85 пикселей.

```svg
<!-- Шаблон блока игрока — координаты (x,y) меняются для каждой позиции -->

<!-- Фон блока -->
<rect x="X" y="Y" width="110" height="85" rx="6"
  fill="#0f0f2080" stroke="#ffffff20" stroke-width="1"/>
<!-- Для активного игрока: stroke="#d4af37" stroke-width="1.5" -->
<!-- Для олл-ина:          stroke="#cc2222" stroke-width="1.5" -->
<!-- Для сфолдившего:      opacity="0.4" -->

<!-- Имя игрока -->
<text x="X+8" y="Y+18" font-size="11" font-weight="500" fill="#dddddd">Акула</text>

<!-- Роль (SB/BB/D) и ставка -->
<text x="X+8" y="Y+30" font-size="9" fill="#888888">(SB) ставка: 280</text>

<!-- Карты рубашкой -->
<rect x="X+8"  y="Y+36" width="28" height="40" rx="3" fill="#1a3a6e" stroke="#2255aa" stroke-width="0.5"/>
<rect x="X+42" y="Y+36" width="28" height="40" rx="3" fill="#1a3a6e" stroke="#2255aa" stroke-width="0.5"/>

<!-- Стек фишек -->
<text x="X+8" y="Y+84" font-size="11" font-weight="500" fill="#d4af37">430</text>

<!-- Таймер (только для активного игрока) -->
<rect x="X" y="Y+80" width="110" height="3" rx="2" fill="#ffffff15"/>
<rect x="X" y="Y+80" width="44"  height="3" rx="2" fill="#d4af37"/>
<!-- Когда мало времени — fill="#ef4444" -->
```

### Позиции 6 блоков вокруг овального стола

```
Место 1 (вверх-центр):    cx=640  cy=155   → x=585  y=118
Место 2 (вверх-лево):     cx=310  cy=220   → x=255  y=183
Место 3 (низ-лево):       cx=310  cy=490   → x=255  y=453
Место 4 (низ-центр, ТЫ):  cx=640  cy=560   → x=585  y=523
Место 5 (низ-право):      cx=970  cy=490   → x=915  y=453
Место 6 (вверх-право):    cx=970  cy=220   → x=915  y=183
```

---

## SVG-схема: карты игрока (открытые)

Карты человека расположены внизу по центру, крупнее чем у ИИ.

```svg
<!-- Левая карта: A♥ -->
<rect x="590" y="530" width="50" height="72" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="596" y="550" font-size="14" font-weight="500" fill="#c0392b">A</text>
<text x="596" y="564" font-size="13" fill="#c0392b">♥</text>
<text x="614" y="595" font-size="13" fill="#c0392b" transform="rotate(180,624,591)">A</text>

<!-- Правая карта: A♠ -->
<rect x="648" y="530" width="50" height="72" rx="4"
  fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="654" y="550" font-size="14" font-weight="500" fill="#1a1a2e">A</text>
<text x="654" y="564" font-size="13" fill="#1a1a2e">♠</text>

<!-- Подсветка выигрышных карт — золотой контур -->
<!-- Добавить поверх карты: -->
<rect x="590" y="530" width="50" height="72" rx="4"
  fill="none" stroke="#d4af37" stroke-width="2"/>

<!-- Название текущей комбинации -->
<text x="648" y="618" text-anchor="middle"
  font-size="11" fill="#4ade80">★ Пара тузов (топ пара)</text>
```

---

## SVG-схема: панель действий

Расположена под картами игрока. Появляется только в ход игрока.

```svg
<!-- Фон панели действий -->
<rect x="210" y="650" width="860" height="100" rx="8"
  fill="#12122080" stroke="#ffffff15" stroke-width="0.5"/>

<!-- Кнопка Fold -->
<rect x="230" y="664" width="130" height="36" rx="5" fill="#44444480"/>
<text x="295" y="687" text-anchor="middle" font-size="12" font-weight="500" fill="#cccccc">Fold</text>

<!-- Кнопка Call -->
<rect x="372" y="664" width="160" height="36" rx="5" fill="#1a4a9060"/>
<text x="452" y="687" text-anchor="middle" font-size="12" font-weight="500" fill="#85b7eb">Call 280</text>

<!-- Кнопка Raise -->
<rect x="544" y="664" width="150" height="36" rx="5" fill="#7a560060"/>
<text x="619" y="687" text-anchor="middle" font-size="12" font-weight="500" fill="#efb347">Raise ▲</text>

<!-- Кнопка All-in -->
<rect x="706" y="664" width="130" height="36" rx="5" fill="#7a150060"/>
<text x="771" y="687" text-anchor="middle" font-size="12" font-weight="500" fill="#f87171">All-in</text>

<!-- Быстрые размеры рейза -->
<rect x="230" y="708" width="120" height="26" rx="4" fill="#ffffff10" stroke="#ffffff20" stroke-width="0.5"/>
<text x="290" y="726" text-anchor="middle" font-size="10" fill="#aaaaaa">½ банка  </text>
<text x="310" y="726" font-size="10" fill="#d4af37">310</text>

<rect x="360" y="708" width="120" height="26" rx="4" fill="#ffffff10" stroke="#ffffff20" stroke-width="0.5"/>
<text x="420" y="726" text-anchor="middle" font-size="10" fill="#aaaaaa">¾ банка  </text>
<text x="440" y="726" font-size="10" fill="#d4af37">465</text>

<rect x="490" y="708" width="120" height="26" rx="4" fill="#ffffff10" stroke="#ffffff20" stroke-width="0.5"/>
<text x="550" y="726" text-anchor="middle" font-size="10" fill="#aaaaaa">1x банк  </text>
<text x="570" y="726" font-size="10" fill="#d4af37">620</text>

<!-- Таймер хода игрока -->
<rect x="230" y="742" width="606" height="4" rx="2" fill="#ffffff15"/>
<rect x="230" y="742" width="394" height="4" rx="2" fill="#d4af37"/>
<!-- Убывает справа налево. Цвет: зелёный > жёлтый > красный -->
```

---

## SVG-схема: левая панель советника

```svg
<!-- Заголовок -->
<text x="24" y="80" font-size="10" fill="#888888" letter-spacing="0.05em">СОВЕТНИК</text>

<!-- Equity -->
<text x="20" y="104" font-size="10" fill="#888888">Equity</text>
<text x="185" y="104" text-anchor="end" font-size="10" font-weight="500" fill="#4ade80">67%</text>
<!-- Полоска equity -->
<rect x="20" y="108" width="160" height="6" rx="3" fill="#ffffff15"/>
<rect x="20" y="108" width="107" height="6" rx="3" fill="#4ade80"/>
<!-- Цвет: >50% = #4ade80, 30-50% = #eab308, <30% = #ef4444 -->

<!-- Pot odds -->
<text x="20" y="130" font-size="10" fill="#888888">Pot odds</text>
<text x="20" y="144" font-size="11" fill="#dddddd">Банк 900 / Колл 280</text>
<text x="20" y="158" font-size="11" fill="#d4af37">3.2 : 1  (24%)</text>

<!-- Рекомендация -->
<rect x="16" y="166" width="168" height="52" rx="5"
  fill="#4ade8015" stroke="#4ade8030" stroke-width="0.5"/>
<text x="24" y="181" font-size="9" fill="#4ade8090">Рекомендация</text>
<text x="24" y="197" font-size="13" font-weight="500" fill="#4ade80">✓ Call</text>
<text x="24" y="210" font-size="10" fill="#4ade8070">Equity выше pot odds</text>

<!-- Сила руки — точки -->
<text x="20" y="236" font-size="10" fill="#888888">Сила руки</text>
<!-- 5 точек: заполненные = активные -->
<circle cx="30"  cy="248" r="5" fill="#d4af37"/>
<circle cx="46"  cy="248" r="5" fill="#d4af37"/>
<circle cx="62"  cy="248" r="5" fill="#d4af37"/>
<circle cx="78"  cy="248" r="5" fill="#ffffff15"/>
<circle cx="94"  cy="248" r="5" fill="#ffffff15"/>
<text x="20" y="266" font-size="10" fill="#d4af37">Средняя</text>

<!-- Статистика сессии -->
<line x1="16" y1="278" x2="184" y2="278" stroke="#ffffff10" stroke-width="0.5"/>
<text x="20" y="296" font-size="10" fill="#888888">СЕССИЯ</text>

<text x="20"  y="314" font-size="11" fill="#888888">Рук</text>
<text x="184" y="314" text-anchor="end" font-size="11" fill="#dddddd">47</text>

<text x="20"  y="332" font-size="11" fill="#888888">Выиграно</text>
<text x="184" y="332" text-anchor="end" font-size="11" fill="#dddddd">38%</text>

<text x="20"  y="350" font-size="11" fill="#888888">Прибыль</text>
<text x="184" y="350" text-anchor="end" font-size="11" fill="#4ade80">+680</text>

<text x="20"  y="368" font-size="11" fill="#888888">VPIP</text>
<text x="184" y="368" text-anchor="end" font-size="11" fill="#dddddd">42%</text>
```

---

## SVG-схема: правая панель лог

```svg
<!-- Заголовок -->
<text x="1094" y="80" font-size="10" fill="#888888" letter-spacing="0.05em">ЛОГ</text>

<!-- Разделитель улицы -->
<text x="1094" y="102" font-size="10" fill="#444455">── Раздача #47 ──</text>

<!-- Записи лога — шаг между строками 18px -->
<!-- Чужие действия: fill="#888888" -->
<!-- Твои действия:  fill="#85b7eb" -->
<!-- Разделители:    fill="#444455", font-size="9" -->

<text x="1094" y="120" font-size="11" fill="#888888">SB: Акула (25)</text>
<text x="1094" y="138" font-size="11" fill="#85b7eb">BB: Ты (50)</text>

<text x="1094" y="156" font-size="9"  fill="#444455">── Префлоп ──</text>

<text x="1094" y="174" font-size="11" fill="#888888">Акула: raise 150</text>
<text x="1094" y="192" font-size="11" fill="#888888">Скала: fold</text>
<text x="1094" y="210" font-size="11" fill="#85b7eb">Ты: call 150</text>
<text x="1094" y="228" font-size="11" fill="#888888">Хаос: fold</text>
<text x="1094" y="246" font-size="11" fill="#888888">Ученик: all-in 320</text>
<text x="1094" y="264" font-size="11" fill="#888888">Математик: call</text>

<text x="1094" y="282" font-size="9"  fill="#444455">── Флоп: K♦ 7♠ 2♥ ──</text>

<text x="1094" y="300" font-size="11" fill="#888888">Акула: bet 200</text>
<text x="1094" y="318" font-size="11" fill="#85b7eb">Ты: raise 480</text>
<text x="1094" y="336" font-size="11" fill="#888888">Акула: call</text>

<text x="1094" y="354" font-size="9"  fill="#444455">── Тёрн: 9♣ ──</text>

<text x="1094" y="372" font-size="11" fill="#888888">Акула: check</text>
<text x="1094" y="390" font-size="11" fill="#85b7eb">Ты: bet 280</text>
<text x="1094" y="408" font-size="11" fill="#d4af37">Акула: думает...</text>
```

---

## SVG-схема: шоудаун (вскрытие карт)

Появляется поверх стола после последней ставки на ривере.

```svg
<!-- Полупрозрачный оверлей -->
<rect x="300" y="260" width="680" height="200" rx="12"
  fill="#0a0a1a" stroke="#d4af3750" stroke-width="1"/>

<!-- Заголовок -->
<text x="640" y="295" text-anchor="middle"
  font-size="13" fill="#888888">Шоудаун</text>

<!-- Акула — проигравший -->
<text x="390" y="320" text-anchor="middle" font-size="11" fill="#888888">Акула</text>
<!-- Карты Акулы (вскрытые) -->
<rect x="365" y="328" width="36" height="52" rx="3" fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="370" y="344" font-size="12" font-weight="500" fill="#1a1a2e">J</text>
<text x="370" y="356" font-size="11" fill="#1a1a2e">♠</text>
<rect x="408" y="328" width="36" height="52" rx="3" fill="#ffffff" stroke="#cccccc" stroke-width="0.5"/>
<text x="413" y="344" font-size="12" font-weight="500" fill="#c0392b">J</text>
<text x="413" y="356" font-size="11" fill="#c0392b">♦</text>
<!-- Имя комбинации проигравшего (тусклое) -->
<text x="390" y="392" text-anchor="middle" font-size="10" fill="#555566">Пара валетов</text>

<!-- VS -->
<text x="640" y="360" text-anchor="middle" font-size="14" fill="#444455">vs</text>

<!-- Ты — победитель -->
<text x="890" y="320" text-anchor="middle" font-size="11" fill="#4ade80">★ Ты</text>
<!-- Карты победителя с золотой подсветкой -->
<rect x="865" y="328" width="36" height="52" rx="3" fill="#ffffff" stroke="#d4af37" stroke-width="2"/>
<text x="870" y="344" font-size="12" font-weight="500" fill="#c0392b">A</text>
<text x="870" y="356" font-size="11" fill="#c0392b">♥</text>
<rect x="908" y="328" width="36" height="52" rx="3" fill="#ffffff" stroke="#d4af37" stroke-width="2"/>
<text x="913" y="344" font-size="12" font-weight="500" fill="#1a1a2e">A</text>
<text x="913" y="356" font-size="11" fill="#1a1a2e">♠</text>
<!-- Комбинация победителя -->
<text x="890" y="392" text-anchor="middle" font-size="10" fill="#4ade80">Пара тузов</text>

<!-- Итог -->
<text x="640" y="430" text-anchor="middle"
  font-size="14" font-weight="500" fill="#d4af37">★ Победитель: Ты  +1 240 фишек</text>
```

---

## SVG-схема: фишка дилера (кнопка D)

Небольшой белый круг с буквой D. Перемещается по часовой стрелке после каждой раздачи.

```svg
<!-- Кнопка дилера — размещается рядом с блоком игрока -->
<circle cx="X" cy="Y" r="10" fill="#ffffff" stroke="#d4af37" stroke-width="1.5"/>
<text x="X" y="Y+4" text-anchor="middle" font-size="10" font-weight="500" fill="#1a1a2e">D</text>
```

Малый блайнд — синий круг с буквой SB:
```svg
<circle cx="X" cy="Y" r="10" fill="#1a4a90" stroke="#85b7eb" stroke-width="1.5"/>
<text x="X" y="Y+4" text-anchor="middle" font-size="8" font-weight="500" fill="#ffffff">SB</text>
```

Большой блайнд — тёмно-жёлтый круг с буквой BB:
```svg
<circle cx="X" cy="Y" r="10" fill="#7a5600" stroke="#d4af37" stroke-width="1.5"/>
<text x="X" y="Y+4" text-anchor="middle" font-size="8" font-weight="500" fill="#ffffff">BB</text>
```

---

## SVG-схема: главное меню (лобби)

```svg
<svg viewBox="0 0 1280 800" xmlns="http://www.w3.org/2000/svg">

  <!-- Фон -->
  <rect width="1280" height="800" fill="#1a1a2e"/>

  <!-- Декоративные масти по углам -->
  <text x="60"  y="120" font-size="80" fill="#ffffff05">♠</text>
  <text x="1140" y="120" font-size="80" fill="#ffffff05">♣</text>
  <text x="60"  y="740" font-size="80" fill="#ffffff05">♥</text>
  <text x="1140" y="740" font-size="80" fill="#ffffff05">♦</text>

  <!-- Заголовок -->
  <text x="640" y="160" text-anchor="middle"
    font-size="42" font-weight="500" fill="#d4af37">♠ POKER AI ♣</text>
  <text x="640" y="192" text-anchor="middle"
    font-size="14" fill="#555566">Texas No-Limit Hold'em</text>

  <!-- Поле имени игрока -->
  <rect x="490" y="220" width="300" height="40" rx="6"
    fill="#0f0f2080" stroke="#ffffff20" stroke-width="0.5"/>
  <text x="510" y="245" font-size="13" fill="#555566">Имя игрока...</text>

  <!-- Кнопки режимов -->
  <rect x="340" y="290" width="240" height="80" rx="10"
    fill="#0f0f2080" stroke="#d4af3750" stroke-width="1"/>
  <text x="460" y="336" text-anchor="middle"
    font-size="15" font-weight="500" fill="#d4af37">Кэш-игра</text>
  <text x="460" y="354" text-anchor="middle"
    font-size="11" fill="#555566">Докупка в любой момент</text>

  <rect x="700" y="290" width="240" height="80" rx="10"
    fill="#0f0f2080" stroke="#ffffff20" stroke-width="1"/>
  <text x="820" y="336" text-anchor="middle"
    font-size="15" font-weight="500" fill="#dddddd">Турнир</text>
  <text x="820" y="354" text-anchor="middle"
    font-size="11" fill="#555566">Фикс. стек, выбывание</text>

  <!-- Уровни блайндов -->
  <text x="640" y="420" text-anchor="middle" font-size="11" fill="#888888">Выбери уровень блайндов</text>

  <!-- 4 кнопки уровней (активная — с золотой рамкой) -->
  <rect x="340" y="432" width="120" height="36" rx="6"
    fill="#0f0f2080" stroke="#d4af37" stroke-width="1.5"/>
  <text x="400" y="455" text-anchor="middle" font-size="13" fill="#d4af37">1 / 2</text>

  <rect x="472" y="432" width="120" height="36" rx="6"
    fill="#0f0f2080" stroke="#ffffff15" stroke-width="0.5"/>
  <text x="532" y="455" text-anchor="middle" font-size="13" fill="#888888">2 / 5</text>

  <rect x="604" y="432" width="120" height="36" rx="6"
    fill="#0f0f2080" stroke="#ffffff15" stroke-width="0.5"/>
  <text x="664" y="455" text-anchor="middle" font-size="13" fill="#888888">5 / 10</text>

  <rect x="736" y="432" width="120" height="36" rx="6"
    fill="#0f0f2080" stroke="#ffffff15" stroke-width="0.5"/>
  <text x="796" y="455" text-anchor="middle" font-size="13" fill="#888888">25 / 50</text>

  <!-- Buy-in -->
  <text x="460" y="510" text-anchor="middle" font-size="11" fill="#888888">Buy-in</text>
  <rect x="390" y="518" width="140" height="36" rx="6"
    fill="#0f0f2080" stroke="#ffffff15" stroke-width="0.5"/>
  <text x="460" y="541" text-anchor="middle" font-size="13" fill="#dddddd">200 фишек</text>

  <!-- Сложность ИИ -->
  <text x="820" y="510" text-anchor="middle" font-size="11" fill="#888888">Сложность ИИ</text>
  <circle cx="722" cy="532" r="5" fill="#d4af37"/>
  <text x="732" y="537" font-size="11" fill="#d4af37">Новичок</text>
  <circle cx="790" cy="532" r="5" fill="#ffffff15"/>
  <text x="800" y="537" font-size="11" fill="#888888">Средний</text>
  <circle cx="862" cy="532" r="5" fill="#ffffff15"/>
  <text x="872" y="537" font-size="11" fill="#888888">Эксперт</text>

  <!-- Кнопка старта -->
  <rect x="490" y="590" width="300" height="50" rx="8"
    fill="#1e4d1a" stroke="#4ade8040" stroke-width="1"/>
  <text x="640" y="621" text-anchor="middle"
    font-size="16" font-weight="500" fill="#4ade80">НАЧАТЬ ИГРУ</text>

</svg>
```

---

## Анимации (описание для разработчика)

| Анимация | Как реализовать в PyQt6 |
|----------|------------------------|
| Карта переворачивается | `QPropertyAnimation` по свойству `width` от 40 до 0 (закрытие) потом от 0 до 40 (открытие с другим содержимым) |
| Фишки летят к победителю | `QPropertyAnimation` по `pos()` виджета фишек |
| Пульсация рамки активного | `QTimer` + чередование `border: 1px solid #d4af37` и `border: 1px solid #d4af3780` |
| Убывающий таймер | `QTimer` каждые 100мс уменьшает ширину `QProgressBar` |
| Карты раздаются | `QPropertyAnimation` по `pos()` от позиции дилера к каждому игроку |
| Докупка ИИ | `QTimer` 2.5 сек задержка + обновление числа стека с анимацией счётчика |

---

## Итоговые размеры всех зон

| Зона | x | y | ширина | высота |
|------|---|---|--------|--------|
| Верхняя панель | 10 | 10 | 1260 | 36 |
| Левый сайдбар (советник) | 10 | 54 | 190 | 630 |
| Центр (стол + действия) | 210 | 54 | 860 | 630 |
| Правый сайдбар (лог) | 1080 | 54 | 190 | 630 |
| Овальный стол | центр 640,360 | — | rx=400 | ry=222 |
| Зона карт игрока | 560 | 520 | 160 | 80 |
| Панель действий | 210 | 650 | 860 | 100 |
