\version "2.24.3"
#(set-global-staff-size 18.25)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #3 "灰 烬 圆 舞 曲"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "钢琴五重奏      /      第二小提琴   /   Violin II"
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
      \fontsize #-2 \smallCaps "Violin II"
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
twoViolin = {
  \clef treble
  R1*3/4 | % 1
  r2 d'4(\pp | % 2
  ees'4 d'4 c'4) | % 3
  e'2( cis'4) | % 4
  r4 f'4.( e'8 | % 5
  g'4 f'4 g'4) | % 6
  d'4(\< g'4. e'8) | % 7
  bes'4(\mp a'4 g'4) | % 8
  a'4.(\p g'8 f'8 e'8) | % 9
  d'4( f'4 a'4) | % 10
  g'4.(\< a'8 bes'8 d''8) | % 11
  cis''4(\mf bes'4 g'4) | % 12
  f'4(\< a'4 c''4) | % 13
  ees''4.( d''8 c''8 bes'8) | % 14
  g'4(\f d''4 c''4) | % 15
  bes'4.(\> a'8 g'4) | % 16
  f'2(\p e'4) | % 17
  d'4(\> f'4 g'4)\pp | % 18
  a'4.( bes'8 a'4) | % 19
  f'4 r2 | % 20
  r4 a'8-.\mf^\markup { \small \italic "pizz." } r8 r8 ees''8-. r8 | % 21
  r8 d'8-. r8 a'8-. f'8-> r8 d'8-. | % 22
  g'8-. r8 bes'8-> r8 r8 | % 23
  r8 e'8-. r8 a'8-. r8 | % 24
  r8\mp bes'8-. r8 g'8-. r4. | % 25
  e'8-. r8 g'8-. r8 cis''8-. | % 26
  r8 f'8-. r8 e'8-. d'8-. r8 a'8-. | % 27
  r8 d'8-. ees'8-. r8 r8 | % 28
  d'8->\mf^\markup { \small \italic "arco" } ees'8-. a'8-> f'8-. r8 cis'8( d'8) | % 29
  g'8-. aes'8-. d''8-> bes'8-. r8 fis'8-. g'8-. | % 30
  cis'8-. d'8-. g'4-> f'8-. | % 31
  r4 a'8-. r8 g'8-. r8 | % 32
  r8\mf a'8-. d''8-. r8 cis''8( d''8) a'8-. | % 33
  bes'8-. a'8-. g'8-> r8 cis''8-. | % 34
  r8 bes'8-. ees''8-. r8 d''8( ees''8) bes'8-. | % 35
  a'8( g'8) e'4-> r8 | % 36
  r4\p d''8---. r8 d''8---. r8 | % 37
  r4 ees''8---. r8 ees''8---. r8 | % 38
  r4 e''8---.\< r8 d''8---. r8 | % 39
  d''8-. ees''8-. bes'8-. d''8-. a'8-. bes'8-. | % 40
  r8\mf d'8-> ees'8-. a'8-> f'8-. d''4 | % 41
  r8 b'8-> c''8-. fis''8-> d''8-. b'4 | % 42
  bes'4->\< a'8( g'8 e'8) | % 43
  cis''4-> d''8( e''8 cis''8) | % 44
  a'8-.\f bes'8-. f''8-> e''8-. d''4-> a'8-. | % 45
  bes'8-. c''8-. g''8-> f''8-. ees''8-. | % 46
  g''8(\ff f''8) bes''4-> a''8( g''8) e''8-. | % 47
  a''8-^ r8 bes''8-^ r4 | % 48
  R1*4/4 | % 49
  r2 a'4.(\ppp^\markup { \small \italic "sul tasto" } bes'8) | % 50
  aes'4( a'4 g'4. aes'8) | % 51
  ges'4.(\< g'8 f'4 e'4) | % 52
  ees'4(\p e'8 f'8 ges'8 g'8 aes'4) | % 53
  a'8(\< bes'8 b'8 c''8) des''4( d''8 ees''8) | % 54
  d''4(\mf ees''8 d''8 c''4.\> b'8) | % 55
  bes'4.(\p a'8 g'4. fis'8) | % 56
  f'4(\> e'8 ees'8 d'2) | % 57
  cis'4(\pp d'4) r2 | % 58
  r2 a'4(\p^\markup { \small \italic "ord." } | % 59
  bes'4 a'4 g'4) | % 60
  a'2(\< g'4) | % 61
  c''4(\mf bes'4 a'4) | % 62
  r4\mp d''4( ees''8 a''8) | % 63
  f''4( e''4 d''4) | % 64
  d''4.(\< c''8 bes'8 a'8) | % 65
  cis''4( e''8 g''8 f''8 e''8) | % 66
  d''4(\f f''8 a''8 d'''4) | % 67
  c'''4(\ff bes''8 a''8 bes''4) | % 68
  a''4.(\> g''8 f''4) | % 69
  g''4(\mf f''4 e''4) | % 70
  f''4.(\mp e''8 d''4) | % 71
  c''4(\> bes'4 f'4) | % 72
  g'4(\p e'4 d'4) | % 73
  cis'4 r2 | % 74
  a'2.\pp | % 75
  bes'4(\> a'2) | % 76
  a'2\ppp r4 | % 77
  R1*3/4 | % 78
}
\score {
<<
  \new Staff << \timing \twoViolin >>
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
