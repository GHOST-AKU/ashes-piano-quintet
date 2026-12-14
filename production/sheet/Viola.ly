\version "2.24.3"
#(set-global-staff-size 18.25)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #3 "灰 烬 圆 舞 曲"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "钢琴五重奏      /      中提琴   /   Viola"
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
  page-count = #2
  ragged-last = ##f
  ragged-bottom = ##f
  ragged-last-bottom = ##f
  print-first-page-number = ##f
  oddHeaderMarkup = \markup \unless \on-first-page \fill-line {
      \fontsize #-1 \italic "Valse des cendres"
      \fontsize #-2 \smallCaps "Viola"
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
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \bar "||" \break
  \tempo \markup { \override #'(box-padding . 0.45) \box \bold "B" \hspace #0.6 \bold "Poco più mosso" } 4 = 80 s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4
  s1*3/4 \break
  s1*3/4
  s1*3/4
  \tempo "Meno mosso" 4 = 72 s1*3/4
  s1*3/4
  \tempo \markup { \normal-text \italic "poco rit." } s1*3/4
  s1*3/4 \bar "||" \break
  \time 2,2,3 7/8 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "C" \hspace #0.6 \bold "Allegro secco" } 4 = 124 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8
  s1*5/8
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8 \break
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 3/4 s1*3/4 \bar "||" \break
  \time 2,2,3 7/8 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "D" \hspace #0.6 \bold "Più mosso" } 4 = 132 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 3/4 \tempo "Sempre in tempo" s1*3/4 \break
  s1*3/4
  s1*3/4
  s1*3/4
  \time 2,2,3 7/8 s1*7/8
  s1*7/8
  \time 2,3 5/8 s1*5/8 \break
  s1*5/8
  \time 2,2,3 7/8 s1*7/8
  \time 2,3 5/8 s1*5/8
  \time 2,2,3 7/8 \tempo \markup { \normal-text \italic "marcatissimo" } s1*7/8
  \time 2,3 5/8 s1*5/8 \bar "||" \pageBreak
  \time 4/4 \tempo \markup { \override #'(box-padding . 0.45) \box \bold "E" \hspace #0.6 \bold "Sospeso" } 4 = 68 s1*4/4
  s1*4/4
  s1*4/4
  s1*4/4
  s1*4/4 \break
  s1*4/4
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
  s1*3/4 \break
  \tempo "Lento" 4 = 56 s1*3/4
  s1*3/4
  \tempo \markup { \normal-text \italic "rit. molto" } s1*3/4
  s1*3/4 \bar "|."
}
altoPart = {
  \clef alto
  d'4(\p^\markup { \small \italic "dolce, espressivo" } ees'8 a'8 f'4) | % 1
  e'4(\< d'8 c'8 d'4) | % 2
  g'4.(\mp f'8 ees'8 d'8) | % 3
  cis'4(\> b8 a4.)\p | % 4
  r4 d'8(\< ees'8 a'4) | % 5
  g'4(\mp f'4 ees'4) | % 6
  d'4.(\> e'8 bes4) | % 7
  a2\p r4 | % 8
  r8\p a8---. r8 d'8---. r8 a8---. | % 9
  r8 bes8---. r8 f'8---. r8 d'8---. | % 10
  r8 g8---. r8 d'8---. r8 bes8---. | % 11
  cis'4(\mp d'8 e'8 cis'4) | % 12
  d'4.(\< c'8 bes8 a8) | % 13
  g4( bes4 d'4) | % 14
  e'4.(\f d'8 cis'4) | % 15
  d'4(\> bes4 a4) | % 16
  a2.\p | % 17
  bes4.( a8 g4) | % 18
  g4(\> cis'4 d'4)\pp | % 19
  a4 r2 | % 20
  r8\mf^\markup { \small \italic "pizz." } d'8-. r8 ees'8-. a8-.-> r8 f'8-. | % 21
  d'8-> r8 a8-. r8 ees'8-. r8 r8 | % 22
  r8 g8-. e'8-. r8 bes8-. | % 23
  a8-. r8 g8-. r8 r8 | % 24
  g8-> r8 d'8-. r8 bes8-. c'8-. cis'8-. | % 25
  r8 e'8-. bes8-. r8 g8-. | % 26
  d'8-.\mp r8 a8-. r8 f'8-> e'8-. d'8-. | % 27
  a8-. r8 cis'8-. d'8-. r8 | % 28
  d'8-> r8 a8-. r8 r8 f'8-. r8 | % 29
  g8-. r8 d'8-. r8 bes8-. r4 | % 30
  r8 c'8-. r8 g8-. r8 | % 31
  a8-> r8 r2 | % 32
  d'8->\f^\markup { \small \italic "arco" } ees'8-. a'8-> f'8-. r8 cis'8( d'8) | % 33
  g'8-. f'8-. e'4-> r8 | % 34
  ees'8-> e'8-. bes'8-> ges'8-. r8 d'8( ees'8) | % 35
  bes8( a8) g4-> r8 | % 36
  r4\p a8---. r8 a8---. r8 | % 37
  r4 bes8---. r8 bes8---. r8 | % 38
  r4 b8---.\< r8 bes8---. r8 | % 39
  a8-. bes8-. g8-. a8-. fis8-. g8-. | % 40
  r4\mf d'8-> ees'8-. a'8-> f'8-. r8 | % 41
  r4 b8-> c'8-. fis'8-> d'8-. r8 | % 42
  g8-.\< a8-. e'4-> d'8-. | % 43
  cis'8-. d'8-. g'4-> e'8-. | % 44
  d'4->\f a8-. cis'8-. d'8( ees'8) f'8-. | % 45
  ees'4-> g'8( f'8 ees'8) | % 46
  e'8(\ff f'8) bes'4-> a'8( g'8) e'8-. | % 47
  f'8-^ r8 e'8-^ r4 | % 48
  R1*4/4 | % 49
  R1*4/4 | % 50
  a'4(\ppp^\markup { \small \italic "sul tasto" } bes'4. aes'8 a'4) | % 51
  g'4(\< aes'8 ges'8 g'4. f'8) | % 52
  e'4.(\p f'8 ges'4 g'8 aes'8) | % 53
  a'4(\< bes'8 b'8 c''4 des''8 c''8) | % 54
  b'4.(\mf bes'8 a'4\> aes'8 g'8) | % 55
  fis'4(\p f'8 e'8 ees'2) | % 56
  d'2(\> cis'4 d'4) | % 57
  a2\pp r2 | % 58
  f'2(\p^\markup { \small \italic "ord." } e'4) | % 59
  d'4.( ees'8 d'4) | % 60
  c'4(\< e'4 g'4) | % 61
  a'4(\mf g'4 e'4) | % 62
  d'4(\mp f'4. e'8) | % 63
  d'4( c'4 bes4) | % 64
  g4(\< bes8 d'8 g'4) | % 65
  e'4( g'4 cis'4) | % 66
  d'4(\f f'8 a'8 c''4) | % 67
  g'4(\ff a'8 bes'8 a'8 f'8) | % 68
  ees'4(\> f'4 g'4) | % 69
  bes'4(\mf g'4 e'4) | % 70
  d'4(\mp^\markup { \small \italic "come all’inizio" } ees'8 a'8 f'4) | % 71
  e'4(\> d'8 c'8 d'4) | % 72
  bes4.(\p a8 g4) | % 73
  a2 r4 | % 74
  f'2(\pp e'4) | % 75
  ees'2( d'4) | % 76
  a2\> r4 | % 77
  d'2.\fermata\ppp | % 78
}
\score {
<<
  \new Staff << \timing \altoPart >>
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
