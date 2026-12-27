// 音效和配乐，全用代码合成
#pragma once
#include <som.hpp>
namespace audio {
inline void som(Mesa& M) {
  auto& X = M.X; M.cam = -24; X.amb(norm(vento(5, 1)), 0, 150, -31);
  for (int i = 0; i < 5; i++) X(passo(i, 230), 3 + i * 6, -19, -.3 + i * .1);
  X(pop(500, 1300), 15, -15, .1); X(papel(.3, 2), 31, -24, .1);                    // 看见钱；弯腰
  X(moeda(.8), 40, -11, .15); X(zunido(.22, 700, 2000), 43, -21); X(brilho_(), 50, -19, .1);   // 捡起来、举高
  X(corta_(3), 66, -9); X(baque(.6, 50), 66, -7); X(crepita(.6, 70, 4), 67, -19); X(assobio_cai(.5), 69, -21);   // 咔
  X(madeira(300, .35), 80, -8); X(boing(.5, 170), 80, -15);                          // 炼气牌子砸头上
  for (int i = 0; i < 6; i++) X(passo(20 + i, 300), 97 + i * 3, -15, .8 - i * .08);
  X(freada(.25), 112, -21, .3); for (int q : {121, 136}) X(baque(.25, 90), q, -19, .35);
  auto& m = M.musica(15, 0); const char* B[] = {"C3", "G2", "A2", "G2"};
  for (int i = 0; i < 4; i++) { m.toca("baixo", baixo, i, B[i], .6, .9, -13); m.ac("dedo", pizz, i + .5, i % 2 ? "D4 G4 B4" : "E4 G4 C5", .3, como(.8, -17, .2)); m.toca("perc", bumbo, i, {}, 0, .6, -17); }
  m.mel("sopro", assobio, 0, "E5:.5 G5:.5 A5:.5 G5:.5 E5:.5 D5:.5 C5:.5 D5:.5", como(1, -19, .15, -10), 1);
  for (int i = 0; i < 3; i++) m.toca("sopro", fagote, 6 + i * .5, std::array<const char*, 3>{"E3", "D3", "C3"}[i], .4, .9, -13);   // 泄气
  for (int i = 0; i < 6; i++) m.toca("dedo2", pizz, 7.25 + i * .5, i % 2 ? "C4" : "C3", .25, .9, -16);
}
}
