#pragma once
#include "historia.hpp"
// 中国人物：头发画成一整顶（黑发），不戴西式帽子
inline void topo(Canvas& c, const Pose& p, Linha fora, Linha testa, const string& cor, const string& esc, const string& bri) {
  double v = limita(p.vira, -.2, .2) * .75; if (p.costas) { for (auto& q : testa) q.y = .34; } else for (auto& q : testa) q.x += v;
  Linha P = fora; P.insert(P.end(), testa.begin(), testa.end()); Path q = cur(P, true, .9);
  c.drawPath(q, F(gl({-.4, -.6}, {.45, .1}, {cor, cor, esc}, {0, .55, 1}))); c.save(); c.clipPath(q);
  c.drawPath(cur({{-.34, -.40}, {-.20, -.50}, {.02, -.54}}), S(.026, bri, .55)); for (double x : {-.26, -.06, .15, .30}) c.drawPath(cur({{x * .8, -.58}, {x + v * .3, -.44}, {x * 1.15 + v * .5, -.26}}), S(.011, bri, .35)); c.restore(); c.drawPath(q, S(ESP * .8));
}
inline Roupa jaqueta(Tecido cor, string gola, string dentro) { return [=](Canvas& c, double, double b, double h, double t, bool k) { tecido(c, b, h, cor); barra_baixo(c, b, h, .88, cor[2]); if (k) return; double x = t * .6;
  cheio(c, pol({{x - .11, -.05}, {x + .11, -.05}, {x, .24 * h}}), F(dentro), .016); for (double s : {-1., 1.}) cheio(c, pol({{x + s * .07, -.07}, {x + s * .20, -.02}, {x + s * .16, .17 * h}, {x + s * .01, .25 * h}}), F(gola), .018);
  c.drawLine(x, .25 * h, x, .98 * h, S(.026, cor[3])); c.drawLine(x, .25 * h, x, .98 * h, S(.009, "#D8D0C0")); for (double s : {-1., 1.}) c.drawLine(x + s * .15, .60 * h, x + s * .23, .76 * h, S(.016, cor[3])); }; }
inline Roupa florida() { return [](Canvas& c, double, double b, double h, double t, bool k) { tecido(c, b, h, {"#E85A62", "#C92F40", "#A82234", "#701424"}); int i = 0; for (double y : passos(.03, h, .155)) { i++; for (double x : passos(-.44, .48, .19)) { double X = x + (i % 2) * .095 + t * .35, Y = y; for (int a = 0; a < 5; a++) c.drawPath(el(X + .026 * std::cos(a * 1.257), Y + .026 * std::sin(a * 1.257), .019, .019), F(i % 2 ? "#FFE3B0" : "#FFC8D0")); c.drawPath(el(X, Y, .013, .013), F("#E8A020")); c.drawLine(X + .04, Y + .03, X + .068, Y + .05, S(.018, "#3E7A4A")); } }
  barra_baixo(c, b, h, .90, "#7A1A2A"); if (k) return; double x = t * .6; cheio(c, pol({{x - .13, -.09}, {x + .13, -.09}, {x + .09, .04}, {x - .09, .04}}), F("#7A1A2A"), .016); c.drawLine(x, .04, x + .03, .88 * h, S(.014, "#701424")); for (double y : {.16, .38, .60}) { c.drawLine(x - .05, y * h, x + .07, y * h, S(.024, "#7A1A2A")); c.drawPath(el(x + .01, y * h, .018, .018), F("#E8B040")); } }; }
inline void elenco() {
  HAT()["pai"] = {0, [](Canvas& c, const Pose& p) { topo(c, p, {{-.505, -.02}, {-.525, -.22}, {-.44, -.45}, {-.22, -.565}, {.05, -.585}, {.28, -.545}, {.46, -.42}, {.525, -.2}, {.505, -.02}}, {{.43, -.12}, {.37, -.25}, {.12, -.30}, {-.14, -.29}, {-.37, -.25}, {-.43, -.12}}, "#4A464C", "#2C282E", "#A8A4A8"); }};
  HAT()["mae"] = {0, [](Canvas& c, const Pose& p) { topo(c, p, {{-.47, .27}, {-.60, .16}, {-.575, .02}, {-.655, -.10}, {-.59, -.24}, {-.61, -.39}, {-.46, -.48}, {-.36, -.62}, {-.17, -.61}, {0, -.69}, {.17, -.61}, {.36, -.62}, {.46, -.48}, {.61, -.39}, {.59, -.24}, {.655, -.10}, {.575, .02}, {.60, .16}, {.47, .27}}, {{.42, .10}, {.40, -.10}, {.27, -.24}, {.05, -.20}, {-.18, -.28}, {-.38, -.14}, {-.42, .10}}, "#33282C", "#1C1518", "#7A5A54"); }};
  HAT()["filho"] = {0, [](Canvas& c, const Pose& p) { topo(c, p, {{-.50, .04}, {-.555, -.20}, {-.49, -.47}, {-.36, -.55}, {-.28, -.68}, {-.12, -.61}, {.04, -.70}, {.18, -.60}, {.36, -.61}, {.42, -.49}, {.545, -.30}, {.50, .04}}, {{.44, -.06}, {.36, -.17}, {.27, -.28}, {.17, -.12}, {.05, -.27}, {-.08, -.10}, {-.20, -.26}, {-.33, -.11}, {-.43, -.05}}, "#2A2630", "#141218", "#6A6478"); }};
  HAT()["chefe"] = {0, [](Canvas& c, const Pose& p) { topo(c, p, {{-.49, .02}, {-.525, -.2}, {-.45, -.46}, {-.24, -.60}, {.06, -.63}, {.32, -.56}, {.49, -.38}, {.52, -.18}, {.49, .02}}, {{.42, -.10}, {.30, -.28}, {.05, -.34}, {-.20, -.36}, {-.27, -.26}, {-.42, -.10}}, "#221E26", "#121016", "#8A8494"); if (p.costas) return; double v = p.vira * .9; for (double s : {-1., 1.}) c.drawPath(ret(v + s * .165 - .115, -.03, v + s * .165 + .115, .125, .03), S(.020, "#26222A")); c.drawLine(v - .05, .03, v + .05, .03, S(.018, "#26222A")); }};
  auto B = [](const char* n, const char* hat, const char* a, const char* b, Roupa r, double wa, double wb, double h) { Personagem x = personagem("marrom"); x.chapeu = hat; x.cab = a; x.cab2 = b; x.roupa = r; x.wa = wa; x.wb = wb; x.h = h; x.calca = "#4A4858"; EL()[n] = x; };
  B("pai", "pai", "#4A464C", "#2C282E", jaqueta({"#F0B858", "#D2912E", "#B07520", "#7A4C12"}, "#B07520", "#E8E2D6"), .265, .345, .95);
  B("mae", "mae", "#33282C", "#1C1518", florida(), .25, .365, .95);
  B("filho", "filho", "#2A2630", "#141218", jaqueta({"#6E9AD8", "#3E6CB4", "#30558F", "#1E3860"}, "#30558F", "#F2F2F2"), .245, .32, .97);
  B("amigo", "plana", "#77727A", "#544E58", simples({"#8A9A5E", "#647642", "#506034", "#343F20"}, "", "", true, "#3A3A24"), .275, .37, .94);
  EL()["pai"].caby = -.4; EL()["pai"].cab = "#8E8A92"; EL()["pai"].cab2 = "#6A666E"; EL()["pai"] = EL()["pai"].comBigode("#4A464C", .72, "escova"); EL()["chefe"].caby = .1; EL()["mae"].calca = "#3A3444";
  HAT()["jiefang"] = {-.300, [](Canvas& c, const Pose& p) { plana(c, p, {"#5E7040", "#8A9A62", "#3C4A28"}); }}; EL()["amigo"].chapeu = "jiefang";
  B("chefe", "chefe", "#221E26", "#121016", terno({"#5A5666", "#34313E", "#282530", "#16141C"}), .265, .335, 1.0);
}
/// 猴爪（拿在手里的平面版）：p = 腕口，ang = 朝向，n = 蜷了几根（可以是小数，正在蜷）
inline void garra2(Canvas& c, V2 p, double ang, double k, double n) {
  c.save(); c.translate(p.x, p.y); c.rotate(ang); c.scale(k); const string cr = "#4A3428", es = "#2A1C16";
  for (int i = 0; i < 4; i++) { double y = -.10 + i * .066, a = (i - 1.5) * .16, u = suav(limita(n - i, 0., 1.)); Linha A{{.20, y}, {.34, y + a * .15}, {.47, y + a * .38 + .012}, {.58, y + a * .62 - .01}}, B{{.20, y}, {.33, y * 1.15 - .015}, {.36, y * 1.15 + .035}, {.25, y * 1.05 + .045}}, d; for (int j = 0; j < 4; j++) d.push_back(A[j] * (1 - u) + B[j] * u); c.drawPath(cur(d), S(.074, TR)); c.drawPath(cur(d), S(.046, u > .5 ? "#5A4032" : cr)); V2 w = d[3] - d[2]; w = w * (.06 / (tam(w) + 1e-6)); c.drawLine(d[3].x, d[3].y, d[3].x + w.x, d[3].y + w.y, S(.03, "#1A1412")); if (u < .5) c.drawPath(el(d[1].x, d[1].y, .03, .03), F("#6A4C3A")); }
  c.drawPath(cur({{.08, .10}, {.17, .21}, {.29, .23}}), S(.07, TR)); c.drawPath(cur({{.08, .10}, {.17, .21}, {.29, .23}}), S(.042, cr)); cheio(c, cur({{-.12, -.085}, {.08, -.13}, {.23, -.125}, {.25, 0}, {.22, .12}, {.05, .12}, {-.12, .085}}, true, 1), F(gl({0, -.13}, {0, .13}, {"#6A4C3A", cr, es})), .026);
  for (int i = 0; i < 11; i++) { double y = -.09 + i * .018; c.drawLine(-.06 + (i % 3) * .02, y, -.21 - (i % 4) * .02, y * 1.35, S(.02, i % 2 ? es : "#6A4C3A")); } c.restore();
}
/// 一只摊开的大手（特写用），中心在原点，宽约 2
inline void palma(Canvas& c, double fecha) {
  auto pele = F(gl({-.6, -.8}, {.5, .8}, {"#FFFDFB", "#F4EEEE", "#D8CCDA"})); double k = 1 - .35 * fecha; cheio(c, ret(-.42, .62, .42, 2.2, .12), F(gl({-.4, 0}, {.4, 0}, {"#E0A242", "#C8892C", "#8E5C18"})), .05); cheio(c, ret(-.46, .60, .46, .84, .08), F("#A06A1E"), .045);
  for (int i = 0; i < 4; i++) { double x = -.45 + i * .30, L = (i == 0 ? .62 : i == 3 ? .58 : .78) * k; Linha d{{x, -.10}, {x * 1.12, -.10 - L * .5}, {x * 1.2, -.10 - L}}; c.drawPath(cur(d), S(.33, TR)); c.drawPath(cur(d), S(.25, "#F6F0F0")); } Linha t{{.50, .30}, {.80, .08}, {.92, -.22 * k}}; c.drawPath(cur(t), S(.35, TR)); cheio(c, cur({{-.62, -.10}, {-.30, -.26}, {.30, -.26}, {.60, -.08}, {.62, .35}, {.42, .70}, {-.42, .70}, {-.64, .30}}, true, 1), pele, .05); c.drawPath(cur(t), S(.27, "#F6F0F0")); c.drawPath(cur({{.30, .62}, {.22, .30}, {.40, .05}}), S(.022, "#BBA8B8")); c.drawPath(cur({{-.46, .10}, {-.10, .02}, {.24, -.08}}), S(.020, "#BBA8B8"));
}
