\version "2.24.3"
#(set-global-staff-size 16.75)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #3 "灰 烬 圆 舞 曲"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "钢琴五重奏      /      钢琴   /   Piano"
 tagline = ##f
}
\paper {
  #(define fonts (set-global-fonts #:roman "TeX Gyre Schola" #:sans "TeX Gyre Heros" #:factor (/ staff-height pt 20)))
  left-margin = 14\mm
  right-margin = 13\mm
  top-margin = 12\mm
  bottom-margin = 13\mm
  indent = 4\mm
  short-indent = 0\mm
  page-count = #3
  ragged-last = ##f
  ragged-bottom = ##f
  ragged-last-bottom = ##f
  print-first-page-number = ##f
  oddHeaderMarkup = \markup \unless \on-first-page \fill-line {
      \fontsize #-1 \italic "Valse des cendres"
      \fontsize #-2 \smallCaps "Piano"
      \fontsize #-1 \fromproperty #'page:page-number-string }
  evenHeaderMarkup = \oddHeaderMarkup
  oddFooterMarkup = ##f
  evenFooterMarkup = ##f
  top-system-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 4) (stretchability . 15))
  markup-system-spacing = #'((basic-distance . 10) (minimum-distance . 8) (padding . 3) (stretchability . 8))
  system-system-spacing = #'((basic-distance . 14) (minimum-distance . 10) (padding . 2.0) (stretchability . 28))
  last-bottom-spacing = #'((basic-distance . 10) (minimum-distance . 6) (padding . 3) (stretchability . 10))
}
timing = {
  \time 3/4 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "A" \hspace #0.6 \bold "Andante, quasi un valzer" } 4 = 72 s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  s1*3/4
  s1*3/4
  s1*3/4 \bar "||"
  \tempo \markup { \override #'(box-padding . 0.45) \box \bold "B" \hspace #0.6 \bold "Poco più mosso" } 4 = 80 s1*3/4
  s1*3/4 \break
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  s1*3/4
  \tempo "Meno mosso" 4 = 72 s1*3/4
  s1*3/4
  \tempo \markup { \normal-text \italic "poco rit." } s1*3/4
  s1*3/4 \bar "||" \break
  \time 2,2,3 7/8 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "C" \hspace #0.6 \bold "Allegro secco" } 4 = 124 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8
  s1*5/8 \pageBreak
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8 \break
  \time 2,2,3 7/8 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 3/4 s1*3/4 \bar "||" \break
  \time 2,2,3 7/8 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "D" \hspace #0.6 \bold "Più mosso" } 4 = 132 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8 \break
  \time 3/4 \tempo "Sempre in tempo" s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  \time 2,2,3 7/8 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8
  s1*5/8 \break
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 \tempo \markup { \normal-text \italic "marcatissimo" } s1*7/8
  \time 2,3 5/8 s1*5/8 \bar "||" \pageBreak
  \time 4/4 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "E" \hspace #0.6 \bold "Sospeso" } 4 = 68 s1*4/4
  s1*4/4
  s1*4/4
  s1*4/4
  s1*4/4
  s1*4/4 \break
  s1*4/4
  s1*4/4
  \tempo \markup { \normal-text \italic "calando" } s1*4/4
  s1*4/4 \bar "||" \break
  \time 3/4 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "F" \hspace #0.6 \bold "Tempo di valzer" } 4 = 74 s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  \tempo "Con fuoco" 4 = 78 s1*3/4
  s1*3/4
  \tempo \markup { \normal-text \italic "allargando" } s1*3/4
  s1*3/4 \bar "||" \break
  \tempo \markup { \override #'(box-padding . 0.45) \box \bold "G" \hspace #0.6 \bold "Ritenuto" } 4 = 68 s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4
  \tempo "Lento" 4 = 56 s1*3/4
  s1*3/4
  \tempo \markup { \normal-text \italic "rit. molto" } s1*3/4
  s1*3/4 \bar "|."
}
upper = {
  \clef treble
  r4\pp^\markup { \small \italic "con pedale" } <a' e''>4-- <f' d''>4 | % 1
  r4 <a' d''>4. f''8 | % 2
  r4 <g' bes'>4 <e' bes'>4 | % 3
  r4 <g' bes'>4 <g' a'>4 | % 4
  r8 f'8( a'8 e''8 f''4) | % 5
  r4\p <g' d''>4 <a' ees''>4 | % 6
  r8 d'8( bes'8 d''8 g''4) | % 7
  r4 <g' bes' d''>4 <e' a' cis''>4 | % 8
  r4\mp <f' a' e''>4-- <f' a' d''>4 | % 9
  r4 <d' f' a'>4 <c' f' bes'>4 | % 10
  r8 d'8 <g' bes'>4 <bes' f''>4 | % 11
  r4 <g' bes' e''>4 <a' cis'' e''>4 | % 12
  r8\mf a'8( d''8 f''8 a''8 d'''8) | % 13
  r8 g'8( bes'8 d''8 f''8 a''8) | % 14
  <g' bes' e''>4->\f r8 <e'' g''>8 <bes' e'' a''>4-> | % 15
  <d'' f''>4\> <cis'' e''>4 <g' bes'>4 | % 16
  r4\p <a' d''>4 r8 e''8 | % 17
  r4 <f' a'>4 <ees' g'>4 | % 18
  r4\pp <cis' g'>4 <d' f'>4 | % 19
  r4 <a' ees''>8---.\p r8 <a' d''>8---. r8 | % 20
  d''8->\f^\markup { \small \italic "senza ped." } ees''8-. a''8-> f''8-. r8 cis''8-. d''8-. | % 21
  r4 <a' ees''>8-.-> r8 <d' a' d''>8-> r8 <f' a'>8-. | % 22
  <bes' e''>8-.-> r8 <g' d''>8-> cis''8-. bes'8-. | % 23
  <cis'' a''>8-> r8 <e'' g''>8-. r8 <cis'' e''>8-. | % 24
  r4\mf <g' bes'>8-> a'8-. d''8-> ees''8-. a''8-. | % 25
  <g' bes'>8-. r8 <cis'' g''>8-> e''8-. cis''8-. | % 26
  <d'' f''>8-> r8 r8 <a' cis''>8-. r8 <d'' e''>8-. r8 | % 27
  <a' ees''>8-.-> r8 <a' d''>8-.-> r8 <a' cis''>8-.-> | % 28
  r8\mp a'8-. r8 g'8-. <f' d''>8-> r8 a'8-. | % 29
  r8 bes'8-. r8 d''8-. <g' bes'>8-> r8 f'8-. | % 30
  r4\mf <e' bes' e''>8-> r8 c''8-. | % 31
  <a' cis''>8-. r8 r8 <bes' d''>8-> r8 <cis'' e''>8-. | % 32
  <f' a' f''>8->\f r8 r8 <e' bes' e''>8-. r8 <d' a' d''>8-> r8 | % 33
  <g' d''>8-.-> r8 <e' bes'>8-> r8 <g' a'>8-. | % 34
  <g' bes' g''>8-> r8 r8 <ges' c'' f''>8-. r8 <ees' bes' ees''>8-> r8 | % 35
  <a' cis'' e''>8-.-> r8 r4 <g' bes'>8-. | % 36
  d''8(\mp^\markup { \small \italic "leggiero" } ees''8 a''4) fis''4---. | % 37
  ees''8( e''8 bes''4) g''4---. | % 38
  e''8(\< f''8 b''4) aes''8( g''8) | % 39
  <fis'' a''>8-> r8 <ees'' g''>8-> r8 <cis'' e''>8-> r8 | % 40
  r4\mf <a' d''>8-> r8 <a' ees''>8-> r8 <a' d''>8-. | % 41
  r4 <fis' b'>8-> r8 <fis' c''>8-> r8 <fis' b'>8-. | % 42
  <g' bes' d''>8->\< r8 <e' bes' cis''>8-> r8 a'8-. | % 43
  <a' cis'' e''>8-> r8 <bes' d'' g''>8-> r8 e''8-. | % 44
  <d' a' d''>8->\f r8 r8 <e' a' e''>8-> <f' a' f''>8-> r8 a'8-. | % 45
  <ees' bes' ees''>8-> r8 <g' c'' g''>8-> r8 <f' bes' f''>8-. | % 46
  <e' bes' e''>8->\ff r8 <g' cis'' g''>8-> r8 <a' e'' a''>8-> r8 <g' cis'' g''>8-. | % 47
  <d'' f'' a'' d'''>8-^ r8 <ees'' g'' bes'' ees'''>8-^ r4 | % 48
  r4\ppp^\markup { \small \italic "una corda, con pedale" } <d''' ees'''>2 r4 | % 49
  r2 a''2 | % 50
  R1*4/4 | % 51
  r4\pp <f'' ges''>2 e''4 | % 52
  r2 <cis''' d'''>2 | % 53
  r4 <a' bes'>4\< <c'' des''>4 <d'' ees''>4 | % 54
  <c'' d'' ees'' e''>2\mp r2 | % 55
  r2 d'''4\pp ees'''4 | % 56
  a''2 f''2 | % 57
  r2 <e'' a''>4\pp <cis'' g''>4 | % 58
  r8\mp^\markup { \small \italic "tre corde, legato" } f'8( a'8 d''8 f''8 a''8) | % 59
  r8 g'8( bes'8 d''8 e''8 g''8) | % 60
  r8 e'8( g'8 c''8 e''8 g''8) | % 61
  r8\< f'8( a'8 c''8 e''8 g''8) | % 62
  r8\mf a'8( d''8 f''8 a''8 d'''8) | % 63
  r8 f'8( bes'8 d''8 f''8 a''8) | % 64
  r8\< g'8( bes'8 d''8 g''8 bes''8) | % 65
  r8 g'8( bes'8 cis''8 e''8 g''8) | % 66
  <d'' f'' a''>4->\f r8 a''8 <d''' f'''>4 | % 67
  <g' c'' e''>4->\ff <bes' d'' f''>4 <d'' f'' bes''>4 | % 68
  <g' bes' ees''>4\> <f' a' d''>4 <ees' g' c''>4 | % 69
  <cis' g' bes'>4\mf <e' a' d''>4 <e' g' cis''>4 | % 70
  r4\mp <a' e''>4-- <f' d''>4 | % 71
  r4 <f' a'>4 <d' bes'>4 | % 72
  r4\p d''8( ees''8 a''8 f''8) | % 73
  e''4(\> d''8 c''8 cis''4) | % 74
  r4\pp <f' a'>4 <d' a'>4 | % 75
  r2 a''4 | % 76
  d'''4\ppp ees'''4 a''4 | % 77
  f''4(^\markup { \small \italic "lasciar vibrare" } e''4 d''4\fermata) | % 78
}
lower = {
  \clef bass
  <d, a,>2. | % 1
  <bes,, f,>2 d4 | % 2
  <g, d>2 r4 | % 3
  <a,, e,>2 e4 | % 4
  <f, c>2. | % 5
  <ees, bes,>2 bes,4 | % 6
  <g, d>4 bes,4 e,4 | % 7
  <a,, e,>2 a,4 | % 8
  <d, a,>2 r4 | % 9
  <bes,, f,>4 f4 d4 | % 10
  <g, d>2 bes,4 | % 11
  <a,, e,>4 a,4 g4 | % 12
  <f, c>2 a,4 | % 13
  <ees, bes,>2 g,4 | % 14
  <bes,, bes,>4 <e, e>4 <a,, a,>4 | % 15
  <d, a,>4 e,4 a,,4 | % 16
  <d, a,>2 r4 | % 17
  <bes,, f,>2 g,4 | % 18
  <a,, e,>2 r4 | % 19
  <d, a,>4 r2 | % 20
  <d, a,>8-.-> r8 d8-. r8 <ees, bes,>8-.-> r8 a,8-. | % 21
  d,8-.-> r8 r8 a,8-. r8 c8-. cis8-. | % 22
  <e, b,>8-> r8 bes,8-. r8 g,8-. | % 23
  <a,, a,>8-.-> r8 r8 e,8-. r8 | % 24
  <g,, g,>8-> r8 d8-. r8 r8 bes,8-. r8 | % 25
  e,8-> r8 bes,8-. r8 e8-. | % 26
  <d, a,>8-.-> r8 e8-. r8 f8-. e8-. d8-. | % 27
  <a,, a,>8-.-> r8 r8 e,8-. r8 | % 28
  d,8-> r8 r8 a,8-. d8-. r8 r8 | % 29
  g,8-> r8 r8 d8-. g8-. r8 r8 | % 30
  <c, g,>8-> r8 r8 g,8-. r8 | % 31
  <a,, a,>8-> r8 r8 e,8-. r8 a,8-. | % 32
  <d, a,>8-> r8 a,8-. r8 <ees, bes,>8-> r8 <d, a,>8-. | % 33
  <g,, g,>8-> r8 e,8-. r8 a,8-. | % 34
  <ees, bes,>8-> r8 bes,8-. r8 <e, b,>8-> r8 <ees, bes,>8-. | % 35
  <a,, a,>8-> r8 r4 e,8-. | % 36
  <d, a,>4 r4 a,4 | % 37
  <ees, bes,>4 r4 bes,4 | % 38
  <e, b,>4 r4 b,4 | % 39
  <bes,, bes,>8-> r8 <g,, g,>8-> r8 <a,, a,>8-> r8 | % 40
  <d, a,>8-.-> r8 r8 d8-. r8 ees8-. r8 | % 41
  <b,, fis,>8-.-> r8 r8 b,8-. r8 c8-. r8 | % 42
  <g,, g,>8-> r8 e,8-. r8 e8-. | % 43
  <a,, a,>8-> r8 e,8-. r8 cis8-. | % 44
  <d, d>8-> r8 r8 <a,, a,>8-> <d, d>8-> r8 <c, c>8-. | % 45
  <ees, ees>8-> r8 <c, c>8-> r8 <bes,, bes,>8-. | % 46
  <e, e>8-> r8 <bes,, bes,>8-> r8 <a,, a,>8-> r8 <e, e>8-. | % 47
  <d, d>8-^ r8 <ees, ees>8-^ r4 | % 48
  r4 <d, a,>2. | % 49
  R1*4/4 | % 50
  R1*4/4 | % 51
  <cis g>2. r4 | % 52
  R1*4/4 | % 53
  <a, e>2 <bes, f>2 | % 54
  <c g>2 r2 | % 55
  R1*4/4 | % 56
  <a, e>2\pp r2 | % 57
  <a,, e,>2 r2 | % 58
  bes,,8 f,8 d2 | % 59
  g,,8 d,8 bes,2 | % 60
  c,8 g,8 c2 | % 61
  f,8 c8 a,4 e4 | % 62
  d,8 a,8 f4 a,4 | % 63
  bes,,8 f,8 d4 f,4 | % 64
  g,,8 d,8 bes,4 d4 | % 65
  a,,8 e,8 a,4 cis4 | % 66
  <d, d>4 a,4 f4 | % 67
  <c, c>4 <bes,, bes,>4 <a,, a,>4 | % 68
  <ees, ees>4 bes,4 c4 | % 69
  <a,, a,>2 e4 | % 70
  <d, a,>2. | % 71
  <bes,, f,>2 d4 | % 72
  <g, d>2 e,4 | % 73
  <a,, e,>2 r4 | % 74
  <d, a,>2. | % 75
  <bes,, f,>2 <a,, e,>4 | % 76
  <d, a,>2. | % 77
  <d, a,>2.\fermata | % 78
}
\score {
<<
 \new PianoStaff <<
  \new Staff << \timing \upper >>
  \new Staff << \lower >>
 >>
>> 
\layout {
  \context {
    \Score
    autoBeaming = ##t
    \override BarNumber.font-size = #-2
    \override BarNumber.break-visibility = ##(#f #f #t)
    \override BarNumber.padding = #1
    \override MetronomeMark.padding = #2
    \override MetronomeMark.font-size = #0
    \override MetronomeMark.break-align-symbols = #'(left-edge staff-bar)
    \override SpacingSpanner.uniform-stretching = ##f
    \override DynamicLineSpanner.staff-padding = #1.2
    \override TextScript.staff-padding = #1.4
    \override StaffGrouper.staff-staff-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 1.4) (stretchability . 9))
    \override StaffGrouper.staffgroup-staff-spacing = #'((basic-distance . 16) (minimum-distance . 10) (padding . 1.5) (stretchability . 13))
  }
  \context { \Staff \accidentalStyle modern }
}
}
