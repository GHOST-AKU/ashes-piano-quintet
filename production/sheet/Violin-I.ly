\version "2.24.3"
#(set-global-staff-size 18.25)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #3 "灰 烬 圆 舞 曲"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "钢琴五重奏      /      第一小提琴   /   Violin I"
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
      \fontsize #-2 \smallCaps "Violin I"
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
oneViolin = {
  \clef treble
  R1*3/4 | % 1
  R1*3/4 | % 2
  r2 a'4(\pp | % 3
  bes'4 e''4 cis''4) | % 4
  d''4.(\p a'8 d''8 e''8) | % 5
  f''4(\< ees''8 d''8 c''8 bes'8) | % 6
  a'8(\mp bes'8 g''4 f''4) | % 7
  e''4.(\> d''8 cis''4)\p | % 8
  d''4(\mp^\markup { \small \italic "cantabile" } ees''8 a''8 f''4) | % 9
  e''4( d''8 c''8 d''8 f''8) | % 10
  bes''4.(\< a''8 g''8 f''8) | % 11
  e''4(\mf g''8 f''8 e''8 cis''8) | % 12
  d''4( f''8 a''8 d'''4) | % 13
  c'''4(\< bes''8 a''8 g''8 f''8) | % 14
  e''8(\f f''8 bes''4 a''4) | % 15
  g''4(\> f''8 e''8 d''8 cis''8) | % 16
  d''2\p r4 | % 17
  r4 a''4(\pp bes''4) | % 18
  e''2( ees''4) | % 19
  d''4 r2 | % 20
  r2 a''8-.->\mf^\markup { \small \italic "secco" } f''8-. r8 | % 21
  d''8-> ees''8-. a''8-> f''8-. r8 cis''8( d''8) | % 22
  bes'8-.-> r8 r8 g''8-. e''8-. | % 23
  cis''8-. d''8-. a'4-> r8 | % 24
  r8\p g''8-. r8 fis''8-. d''8( ees''8) bes'8-. | % 25
  a'8-> bes'8-. e''8-. r8 r8 | % 26
  f''8(\< e''8) d''8-. r8 a''4-> g''8-. | % 27
  f''8-.\mf e''8-. cis''4-> r8 | % 28
  r4 ees''8(\mp d''8) a'8( bes'8 f''8) | % 29
  g''8( f''8) d''8-. r8 bes'8( a'8) f'8-. | % 30
  e'8-. f'8-. c''4-> bes'8-. | % 31
  a'4( g'8\< bes'8 cis''8 e''8) | % 32
  f''4.(\f e''8 d''4 a''8) | % 33
  bes''4( g''8 f''8 e''8) | % 34
  ees''4( d''8 c''8) g''4-> f''8-. | % 35
  e''8( ees''8) cis''4-> r8 | % 36
  r4\p^\markup { \small \italic "ironico" } fis''8---. r8 fis''8---. r8 | % 37
  r4 g''8---. r8 g''8---. r8 | % 38
  r4 aes''8---.\< r8 g''8---. r8 | % 39
  fis''8-. g''8-. ees''8-. fis''8-. d''8-. ees''8-. | % 40
  d''8->\mf ees''8-. a''8-> f''8-. d'''4-> c'''8-. | % 41
  b''4( a''8 g''8) f''8( ees''8 d''8) | % 42
  cis''8(\< d''8) a''4-> f''8-. | % 43
  e''8( f''8) bes''4-> g''8-. | % 44
  f''16(\f g''16 a''8) d'''8-> cis'''8-. bes''8( a''8) g''8-. | % 45
  f''16( g''16 aes''8) ees'''8-> d'''8-. c'''8-. | % 46
  bes''8(\ff a''8) e'''4-> ees'''8( d'''8) cis'''8-. | % 47
  d'''8-^ r8 ees'''8-^ r4 | % 48
  R1*4/4 | % 49
  a'2(\ppp^\markup { \small \italic "sul tasto, senza vibr." } bes'4 aes'4) | % 50
  a'4.( g'8 aes'4 ges'4) | % 51
  g'4(\< fis'8 f'8 e'4. f'8) | % 52
  e'8(\p f'8 ges'8 g'8) aes'4( a'8 bes'8) | % 53
  b'8(\< c''8 des''8 d''8) ees''4.( d''8) | % 54
  e''2(\mf ees''8\> d''8 des''8 c''8) | % 55
  b'4(\p a'4 aes'4 g'4) | % 56
  fis'4.(\> f'8 e'2) | % 57
  ees'2(\pp d'4) r4 | % 58
  r4\p^\markup { \small \italic "ordinario" } f''4.( e''8 | % 59
  d''4 c''4 bes'4) | % 60
  a'4(\< d''8 g''8 f''8 e''8) | % 61
  f''4.(\mf e''8 d''8 cis''8) | % 62
  d''4( ees''8 a''8 f''4) | % 63
  e''4( d''8 c''8 d''8 f''8) | % 64
  bes''4.(\< a''8 g''8 f''8) | % 65
  e''8( f''8 g''8 bes''8 a''8 g''8) | % 66
  f''4(\f a''8 d'''8 f'''4) | % 67
  e'''4(\ff d'''8 c'''8 d'''4) | % 68
  c'''8(\> bes''8 a''8 g''8 f''8 ees''8) | % 69
  e''4.(\mf d''8 cis''4) | % 70
  d''2(\mp a'4) | % 71
  bes'4.(\> a'8 g'4) | % 72
  a'2(\p f'4) | % 73
  e'4 r2 | % 74
  r4\pp d''4( ees''8 a''8) | % 75
  f''4( e''4 d''4) | % 76
  ees''2(\> d''4) | % 77
  d''2.\fermata\ppp | % 78
}
\score {
<<
  \new Staff << \timing \oneViolin >>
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
