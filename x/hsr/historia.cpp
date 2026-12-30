// A sua historia comeca aqui. Edite nesta ordem: roteiro.tsv, plano.hpp (camera), lugares.hpp (cenario), personagens.hpp, som.hpp.
#include "historia.hpp"
#include "plano.hpp"
#include "som.hpp"
Historia historia() {


  auto cs = cenas(); if (FILE* f = fopen("hsr/clipes.txt", "w")) { for (auto& c : cs) fprintf(f, "%s %d %d\n", c.nome.c_str(), c.q0, c.q1); fclose(f); }
  return {.nq = NQ, .clipes = cs, .emendas = trocas(), .som = audio::som};
}
