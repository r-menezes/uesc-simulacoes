# Roteiro Prático: Seleção vs. Deriva Ecológica

Este roteiro foi elaborado para guiar a exploração do **Simulador de Comunidade Ecológica** nas aulas práticas da UESC. O objetivo é compreender como diferenças determinísticas de aptidão (Seleção) e flutuações aleatórias (Deriva) interagem para definir o destino de populações competidoras.

---

### Preparação
Abra o simulador e observe o painel lateral com os parâmetros. Lembre-se conceitualmente:
*   **Seleção (Diferença de aptidão):** Representada pelo parâmetro $r_e$. Espécies com maior taxa de crescimento têm vantagem determinística.
*   **Deriva (Estocasticidade/Ruído):** Representada por $\varepsilon$. Reflete eventos aleatórios demográficos ou ambientais que geram flutuações na abundância, independentes da competição.

---

### Questão 1: O cenário estritamente neutro (Predomínio absoluto da Deriva)
Ajuste a Assimetria de aptidão ($log_{10}|r_e|$) para seu valor mínimo (-5.0, o que torna as espécies virtualmente idênticas em aptidão). Ajuste a matriz de interação para $\alpha = 1.0$ e aumente o ruído ambiental para $\varepsilon = 0.5$.
**Pergunta:** Analisando o gráfico das 500 realizações, o que observamos acontecer com a abundância relativa em trajetórias isoladas (como a Realização #1) ao longo do tempo? Por que a "Média do ensemble" tende a se manter próxima a 0.5, mesmo quando muitas populações individuais caminham para o mono-domínio (fixação/extinção)?

### Questão 2: A força da Seleção em ambiente previsível
Agora, configure uma vantagem clara para a Espécie 2: ajuste o $log_{10}|r_e|$ para $-1.0$ (o que é uma grande diferença em escala log), garantindo que a opção "Espécie 2 mais rápida" esteja ativada. Zere completamente o ruído ($\varepsilon = 0.0$).
**Pergunta:** Descreva o processo de exclusão competitiva. Ele ocorre de forma previsível e sempre favorece a mesma espécie? Explique como esse cenário ilustra a seleção direcional pura na comunidade biológica.

### Questão 3: Quando a Deriva ofusca a Seleção
Mantenha a clara vantagem de aptidão da Espécie 2 ($log_{10}|r_e| = -1.0$) do cenário anterior, mas agora eleve o ruído drasticamente (ex: $\varepsilon = 1.5$). Simule algumas vezes.
**Pergunta:** A espécie "melhor adaptada" (Espécie 2) sempre vence a competição exclusora? Observe as métricas rápidas no rodapé (taxas de fixação e extinção da Sp1). O que esse resultado nos ensina sobre a eficácia da seleção em ambientes altamente imprevisíveis ou em populações sujeitas a grande estocasticidade demográfica?

### Questão 4: O papel estabilizador da competição intraespecífica ($\alpha$) face à Deriva
Deixe as espécies em situação quase neutra novamente ($log_{10}|r_e| = -3.0$). Ajuste a diagonal de auto-inibição (competição intraespecífica) para $\alpha = 1.5$. Reduza o ruído para $\varepsilon = 0.0$ e veja que a coexistência de 50%/50% se estabelece perfeitamente (o limite determinístico de Lotka-Volterra com $\alpha > 1$). Agora aplique um ruído moderado ($\varepsilon = 0.4$) e prolongue o tempo (Duração $T = 200$). 
**Pergunta:** A força de coexistência determinística consegue proteger a comunidade das extinções geradas pelo ruído a longo prazo? O que deve acontecer com qualquer sistema fechado de espécies competidoras dado um tempo evolutivo infinito sob fortes eventos estocásticos?

### Questão 5: O tempo de exclusão e a variação
Aumente a duração da simulação para $T = 150$. Deixe a espécie 2 com uma vantagem sutil ($log_{10}|r_e| = -2.5$) com ruído médio ($\varepsilon = 0.3$).
**Pergunta:** Compare as diferentes realizações (linhas cinzas transparentes). Embora a tendência geral (traçada pela média) se direcione paulatinamente para uma diminuição da abundância da espécie 1, a duração para a extinção definitiva é a mesma em todas as replicações do ecossistema? Como a deriva ecológica afeta o ritmo com que a exclusão ocorre na natureza em comparação a um modelo apenas determinístico?

### Questão 6: Síntese e Aplicação no Mundo Real
Através da manipulação das forças de Seleção ($r_e$, $\alpha$) e de Deriva ($\varepsilon$), vimos que dinâmicas ecológicas não são pautadas apenas sobre "qual indivíduo/espécie sobrevive melhor".  
**Pergunta:** De maneira geral, relacione essas observações sistêmicas com a conservação da biodiversidade. Como intervenções antrópicas que causam grande isolamento de populações e diminuição populacional acabam limitando o poder da *Seleção* (adaptação local) em favor de fortes flutuações guiadas pela *Deriva*? O que isso representa para o risco de extinção de espécies raras?

---
*Ecologia de Populações e Comunidades - UESC, Bahia.*
EOF