#pragma once
#include "p2.hpp"
#include "fim0.hpp"
const int NQ = Q0("FIM");
inline vector<Clipe> cenas() { auto r = cenas0(); add1(r); add2(r); return r; }
inline vector<Emenda> trocas() { return {}; }
