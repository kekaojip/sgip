#pragma once
#include "personagens.hpp"
const int NQ = 150;
inline vector<Clipe> cenas() {
  Tons tons{.csombra = "#4A4478", .esc = "#6E68A8", .luz = "#FFE9C0", .ar = {"#CFE2F4", 22, 260, .72}, .florada = .22, .vinheta = .16}; auto ab = [](double) { return 5.; };
  return {
      {.nome = "A", .q0 = 0, .q1 = 54, .cam = {{0, {-1.35, -6.7, 1.75}, {-.35, 1.0, 1.55}, 1330}, {30, {-.55, -5.7, 1.25}, {.22, -1.2, 1.02}, 1400}, {54, {.05, -5.3, 1.05}, {.42, -1.5, 1.12}, 1440}}, .sol = SOL, .tons = tons, .fo = {{0, 5.6}, {54, 4.0}}, .ab = ab, .mundo = lugar_A, .cena = cena_A},
      {.nome = "B", .q0 = 54, .q1 = 150, .cam = {{54, {-.10, -4.25, .95}, {.34, -1.5, 1.30}, 1230}, {92, {.12, -4.15, 1.05}, {.40, -1.5, 1.24}, 1230}, {112, {.55, -5.0, 1.15}, {.88, -1.4, 1.14}, 1260}, {150, {.70, -4.75, 1.15}, {.90, -1.4, 1.14}, 1290}}, .sol = SOL, .tons = tons, .treme = {{double(KA), .035, 6}, {double(KA + 14), .012, 4}}, .fo = {{54, 2.9}, {92, 2.8}, {112, 3.6}, {150, 3.4}}, .ab = ab, .mundo = lugar_A, .cena = cena_B},
  };
}
inline vector<Emenda> trocas() { return {}; }
