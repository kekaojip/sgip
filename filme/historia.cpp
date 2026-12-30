#include "historia.hpp"
#include "elenco.hpp"
#include "lugares.hpp"
#include "cenas.hpp"
Historia historia() { elenco(); CONGELA() = [](int q) { return q >= q_mai + 3 && q < q_shi ? int(q_mai) + 3 : q; }; auto c = cenas(); return {.nq = NQ, .clipes = c, .emendas = {}, .som = nullptr}; }
