\version "2.24.3"
#(set-global-staff-size 18.25)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #3 "灰 烬 圆 舞 曲"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "钢琴五重奏      /      大提琴   /   Cello"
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
      \fontsize #-2 \smallCaps "Cello"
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
celloPart = {
  \clef bass
  R1*3/4 | % 1
  bes,2(\pp a,4) | % 2
  g,2( b,4) | % 3
  a,2. | % 4
  f,4( a,4 d4) | % 5
  ees2(\< d4) | % 6
  g,4(\mp bes,4 e4) | % 7
  a,2\> r4\p | % 8
  d4\mp^\markup { \small \italic "pizz." } r4 a,4 | % 9
  bes,4 f4 r4 | % 10
  g,4 r4 d4 | % 11
  a,4 e4 a,4 | % 12
  f2(\<^\markup { \small \italic "arco" } e4) | % 13
  ees4.( f8 g4) | % 14
  bes,4(\f d4 a,4) | % 15
  d4(\> e4 cis4) | % 16
  d4(\mp^\markup { \small \italic "espressivo" } ees8 a8 f4) | % 17
  e4(\> d8 c8 d4) | % 18
  a,2\p r4 | % 19
  r2 d8---.\mp^\markup { \small \italic "pizz." } ees8---. | % 20
  d8->\f r8 a,8-. r8 ees8-> d8-. r8 | % 21
  d,8-> r8 a,8-. r8 f,8-. e,8-. ees,8-. | % 22
  e,8-> r8 bes,8-. r8 e8-. | % 23
  a,8-. r8 e8-. r8 cis8-. | % 24
  g,8->\mp r8 d8-. r8 ees8-. r8 bes,8-. | % 25
  e,8-> r8 r8 bes,8-. r8 | % 26
  d8-> r8 cis8-. r8 c8-. r8 a,8-. | % 27
  a,8-> r8 r4. | % 28
  d,4->\mf^\markup { \small \italic "arco" } a,8-. a,8-. ees8( d8) a,8-. | % 29
  g,4-> d8-. d8-. aes8( g8) d8-. | % 30
  c8-> r8 g,8-. a,8-. bes,8-. | % 31
  a,8-> r8 e8-. r8 cis8-. r8 | % 32
  d8->\f r8 a,8-. r8 ees8-> d8-. r8 | % 33
  g,8-. r8 bes,8-> r8 a,8-. | % 34
  ees8-> r8 bes,8-. r8 e8-> ees8-. r8 | % 35
  a,8-> r8 e8-. r8 cis8-. | % 36
  d,4--\mp r4 a,4-- | % 37
  ees,4-- r4 bes,4-- | % 38
  e,4--\< r4 b,4-- | % 39
  bes,8-> r8 g,8-> r8 a,8-> r8 | % 40
  d,4->\mf r8 d8-> ees8-. a8-> f8-. | % 41
  b,4-> r8 b,8-> c8-. fis8-> d8-. | % 42
  g,8->\< r8 bes,8-> r8 e8-. | % 43
  a,8-> r8 cis8-> r8 g8-. | % 44
  d,8-.\f a,8-. d8-> cis8-. d8( ees8) f8-. | % 45
  ees,8-. bes,8-. ees8-> d8-. c8-. | % 46
  e,8->\ff r8 bes,8-> e8-. a,8-> e8-. cis8-. | % 47
  d,8-^ r8 ees,8-^ r4 | % 48
  R1*4/4 | % 49
  R1*4/4 | % 50
  r2 a4(\ppp^\markup { \small \italic "sul tasto" } bes4) | % 51
  aes4.(\< a8 g4 aes4) | % 52
  ges4(\p g8 f8) e4( f8 ges8) | % 53
  g4.(\< aes8 a8 bes8 b4) | % 54
  c'2(\mf b4\> bes4) | % 55
  a4.(\p aes8 g4 fis4) | % 56
  f4(\> e4 ees4 d4) | % 57
  a,2\pp r4 a,8(\mp^\markup { \small \italic "ord." } cis8) | % 58
  d4(\mf^\markup { \small \italic "molto cantabile" } ees8 a8 f4) | % 59
  e4( d8 c8 d4) | % 60
  g4.(\< f8 ees8 d8) | % 61
  cis8(\f d8 e4 a,4) | % 62
  f2(\mf e4) | % 63
  d4( f4 bes4) | % 64
  g4(\< f4 ees4) | % 65
  e4( g8 f8 e8 cis8) | % 66
  d4(\f f8 a8 d'4) | % 67
  g4(\ff a8 bes8 a8 g8) | % 68
  ees4.(\> f8 g4) | % 69
  a4(\mf g8 e8 cis4) | % 70
  d2(\mp c4) | % 71
  bes,2(\> a,4) | % 72
  g,2(\p e,4) | % 73
  a,2 r4 | % 74
  d2.\pp | % 75
  bes,2(\> a,4) | % 76
  d2\ppp r4 | % 77
  d,2.\fermata\ppp | % 78
}
\score {
<<
  \new Staff << \timing \celloPart >>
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
