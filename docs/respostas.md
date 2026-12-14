# Perguntas, respostas e correções

Gerado por `poetry run task evaluate`. Corretor: `gemini-3.7-flash`. Nota: correta = 1, parcial = 0,5, incorreta = 0.

| # | Pergunta | Sem RAG | Com RAG |
|--:|---|---|---|
| 1 | Como faço para trocar um pneu furado e onde fica o macaco? | parcial | parcial |
| 2 | Qual óleo de motor devo usar e qual a viscosidade? | parcial | correta |
| 3 | O que fazer se o motor superaquecer? | parcial | correta |
| 4 | Como instalar uma cadeirinha infantil usando as ancoragens ISOFIX? | correta | correta |
| 5 | Posso levar uma criança no banco da frente? Dá para desativar o airbag? | parcial | correta |
| 6 | Como troco a bateria da chave canivete? | parcial | correta |
| 7 | Como conectar meu celular por Bluetooth? | incorreta | correta |
| 8 | Como substituir um fusível queimado? | correta | correta |
| 9 | Posso rebocar o carro? Que cuidados devo ter? | parcial | correta |
| 10 | Como limpar e trocar as palhetas do limpador de para-brisa? | correta | correta |
| 11 | Como verificar o nível do líquido de arrefecimento? | parcial | correta |
| 12 | Onde encontro a pressão correta dos pneus? | correta | parcial |
| 13 | Para que serve a luz de advertência do air bag e quando ela indica problema? | correta | correta |
| 14 | A luz do TPMS acendeu, o que significa? | correta | correta |

## 1. Como faço para trocar um pneu furado e onde fica o macaco?

**Referência:** Freio de estacionamento aplicado, transmissão em P (CVT) ou R (manual) e calço na roda diagonalmente oposta. O macaco e o pneu reserva ficam sob o carpete do porta-malas. Soltar as porcas uma ou duas voltas, posicionar o macaco no ponto de elevação, levantar, retirar as porcas e o pneu. Instalar o reserva, apertar as porcas alternadamente, baixar o veículo e apertar com torque de 113 N.m.

**Páginas esperadas:** 237, 238, 239, 240

**Sem RAG: parcial.** A resposta explica detalhadamente o procedimento e informa corretamente a localização do macaco sob o carpete do porta-malas. No entanto, deixa de mencionar pontos importantes presentes na referência: a utilização do calço na roda diagonalmente oposta e a especificação de torque de aperto das porcas (113 N.m).

<details><summary>Ver resposta</summary>

Trocar o pneu do **Nissan Kicks** é um processo relativamente simples, mas exige atenção à segurança. Abaixo você encontra a localização do macaco e o passo a passo para a troca.

---

**1. Onde fica o macaco e as ferramentas?**

Tanto o macaco quanto o triângulo, a chave de roda e o pneu reserva (estepe) ficam no **porta-malas**:

1. Abra a tampa do porta-malas.
2. Levante a tampa do assoalho (o carpete rígido).
3. Você verá o **estepe**. 
4. O **macaco**, a chave de roda e o gancho de reboque ficam acomodados dentro de um suporte de isopor/plástico no centro da roda do estepe (ou em uma bolsa de ferramentas fixada na lateral/dentro do pneu, dependendo do ano/versão).
5. Para retirar o estepe e o macaco, desenrosque a borboleta plástica central no sentido anti-horário.

---

**2. Passo a passo para trocar o pneu**

**Passo 1: Segurança em primeiro lugar**
* Estacione o carro em um local **plano, firme e seguro** (longe do fluxo de trânsito, se possível).
* Ligue o **pisca-alerta**.
* Puxe o **freio de estacionamento (freio de mão)** com firmeza.
* Coloque o câmbio na posição **"P"** (se for automático/CVT) ou engate a **1ª marcha ou ré** (se for manual).
* Desligue o motor e posicione o triângulo de sinalização a uma distância segura atrás do carro.

**Passo 2: Afrouxar os parafusos (com o carro ainda no chão)**
* Com a chave de roda, gire os 4 parafusos da roda furada no sentido anti-horário apenas cerca de **meia volta** (apenas para quebrar a pressão). **Não retire os parafusos agora.**

**Passo 3: Posicionar o macaco**
* Localize os **pontos de apoio do macaco** embaixo do carro. Há pequenas ranhuras/entalhes na borda metálica inferior, perto de cada roda (cerca de 15 a 20 cm da caixa de roda). 
* *Atenção:* Nunca apoie o macaco no assoalho de lata, apenas na borda reforçada do chassi indicada no manual.

**Passo 4: Levantar o veículo**
* Gire a manivela do macaco no sentido horário para subir o carro.
* Levante até que o pneu furado fique a cerca de **3 a 5 centímetros do chão** (lembre-se de que o estepe cheio precisará de um pouco mais de espaço para entrar).

**Passo 5: Trocar a roda**
* Termine de soltar os parafusos e retire-os.
* Remova a roda com o pneu furado (uma dica de segurança: coloque a roda que saiu deitada embaixo do carro, perto do macaco, como apoio emergencial).
* Encaixe o estepe no cubo da roda.
* Coloque os parafusos e aperte-os inicialmente com as mãos até o final, e depois dê um aperto leve com a chave de roda.

**Passo 6: Abaixar o carro e aperto final**
* Gire a manivela do macaco no sentido anti-horário até que o carro pouse totalmente no chão e recolha o macaco.
* Com o carro no chão, dê o **aperto final** nos parafusos com a chave de roda. 
* **Importante:** Aperte em formato de **cruz/estrela** (aperte um parafuso, depois o oposto, e não o vizinho) para garantir que a roda assente de maneira uniforme.

---

**⚠️ Dicas e Alertas Importantes sobre o Kicks:**
* **Estepe de uso temporário:** Na maioria das versões do Kicks, o estepe é do tipo fino (temporário). Com ele, a velocidade máxima permitida é de **80 km/h**, e você deve utilizá-lo apenas até chegar ao borracheiro mais próximo.
* Guarde o pneu furado e todas as ferramentas de volta no porta-malas e aperte a trava central para evitar barulhos com o carro em movimento.

</details>

**Com RAG: parcial.** A resposta traz quase todas as informações e medidas de segurança corretas, incluindo a localização do macaco, mas omitiu etapas essenciais do procedimento de troca: a instalação da roda reserva, o aperto alternado inicial das porcas e o ato de descer o veículo antes do aperto final com o torquímetro. Páginas recuperadas: 239 238 239 240 237.

<details><summary>Ver resposta</summary>

Com base nos trechos fornecidos, seguem as instruções sobre onde fica o macaco e o procedimento para a troca do pneu:

****Onde fica o macaco****
* O macaco fica no porta-malas: abra a porta traseira e levante o carpete do compartimento do porta-malas [pág. 238].
* Para removê-lo, solte-o de sua fixação girando o engate da haste na sua extremidade manualmente no sentido anti-horário (se necessário, retire o pneu reserva primeiro para facilitar o acesso) [pág. 238].

---

****Como fazer para trocar um pneu furado****

1. **Preparação e segurança:**
   * Ligue as luzes de emergência, estacione em uma superfície nivelada e firme, e acione o freio de estacionamento [pág. 237, 239].
   * Coloque a transmissão em P (Park) se for CVT, ou R (Ré) se for manual [pág. 237, 238].
   * Desligue o motor, levante o capô e peça a todos os passageiros que saiam e fiquem em local seguro [pág. 237].
   * Coloque calços (blocos adequados) na frente e atrás da roda diagonalmente oposta ao pneu furado para evitar que o carro se mova [pág. 238].

2. **Acesso às ferramentas e pneu reserva:**
   * Abra a porta traseira, levante o carpete do porta-malas e remova o macaco e o pneu reserva [pág. 238].

3. **Início do procedimento:**
   * Com a chave de roda, solte cada porca da roda em uma ou duas voltas no sentido anti-horário (não as remova até que o pneu esteja fora do chão) [pág. 239].
   * Posicione o macaco sob o ponto de elevação correto, alinhando a canaleta do apoio do macaco entre os dois encaixes dianteiros ou traseiros [pág. 239].

4. **Levantamento e troca:**
   * Segure firmemente a alavanca do macaco e a haste com as duas mãos e levante o veículo cuidadosamente até tirar o pneu do chão [pág. 239].
   * Remova as porcas da roda e retire o pneu furado [pág. 239].

5. **Finalização:**
   * O mais rapidamente possível, aperte as porcas de roda com um torquímetro no torque especificado de 113 N.m [pág. 240].
   * Ajuste a pressão do pneu a frio [pág. 240].
   * Guarde o pneu reserva/trocado, reinstale o macaco em seu compartimento de armazenagem, coloque o carpete/tampa e feche a porta traseira [pág. 240].

</details>

## 2. Qual óleo de motor devo usar e qual a viscosidade?

**Referência:** Óleo de motor Genuíno Nissan, classificação API SN ou superior e ILSAC GF-5, viscosidade SAE 5W-30.

**Páginas esperadas:** 283, 285

**Sem RAG: parcial.** A resposta menciona os pontos essenciais da referência (óleo genuíno Nissan, API SN ou superior, ILSAC GF-5 e viscosidade SAE 5W-30), porém contradiz a referência ao afirmar que a viscosidade padrão/preferencial é a SAE 0W-20 e colocar a 5W-30 apenas como alternativa.

<details><summary>Ver resposta</summary>

Para o **Nissan Kicks** (equipado com o motor 1.6 16V flex), a recomendação oficial da Nissan é:

**1. Viscosidade Recomendada**
* **Preferencial / Padrão de fábrica:** **SAE 0W-20**
  *(Proporciona maior economia de combustível, melhor partida a frio e proteção do motor).*
* **Alternativa aceita:** **SAE 5W-30** 
  *(Pode ser utilizado caso o 0W-20 não esteja disponível, conforme previsto no manual do proprietário).*

---

**2. Tipo e Especificações do Óleo**
* **Composição:** **100% Sintético**
* **Classificação de desempenho:** **API SP** (ou API SN) e **ILSAC GF-5** ou **GF-6**

---

**3. Informações Adicionais Úteis**
* **Quantidade recomendada:** Aproximadamente **4,3 litros** (já considerando a troca obrigatória do filtro de óleo).
* **Marcas recomendadas:** Óleo Genuíno Nissan (fabricado em parceria com grandes marcas) ou marcas de primeira linha que atendam às especificações acima (como *Shell Helix Ultra, Motul, Mobil 1, Castrol, TotalEnergies, Lubrax*).
* **Intervalo de troca:** A cada **10.000 km** ou **1 ano** (o que ocorrer primeiro). Em caso de uso severo (trânsito urbano intenso, trajetos curtos), reduza para **5.000 km** ou **6 meses**.

> **Dica:** Sempre troque o **filtro de óleo** junto com o lubrificante para não contaminar o óleo novo.

</details>

**Com RAG: correta.** A resposta apresenta todos os pontos essenciais exigidos pelo manual presentes na referência: recomendação do Óleo de motor Genuíno Nissan, especificações API SN ou superior e ILSAC GF-5, e viscosidade SAE 5W-30. Páginas recuperadas: 283 285 261 282 260.

<details><summary>Ver resposta</summary>

De acordo com o manual, você deve usar:

* **Óleo:** Óleo de motor Genuíno Nissan com classificação API SN ou superior e classificação ILSAC GF-5 [pág. 283].
* **Viscosidade:** SAE 5W-30 [pág. 283, 285].

</details>

## 3. O que fazer se o motor superaquecer?

**Referência:** Não continuar dirigindo. Parar em local seguro, acionar o freio de estacionamento, câmbio em P (CVT) ou N (manual), sem desligar o motor. Desligar o ar-condicionado, abrir os vidros, aquecimento e ventilador no máximo. Nunca tirar a tampa do radiador quente nem abrir o capô com vapor saindo; se sair vapor ou líquido, desligar o motor. Verificar correias, ventilador e vazamentos, conferir o nível do líquido depois de esfriar e levar a uma concessionária.

**Páginas esperadas:** 243

**Sem RAG: parcial.** A resposta traz vários procedimentos corretos (não abrir a tampa quente, desligar o A/C, ligar o ar quente, verificar vazamentos e nível após esfriar), porém contradiz a instrução inicial do manual ao mandar desligar o motor logo após parar. O manual instrui a manter o motor ligado (em P ou N) com o aquecedor e o ventilador no máximo para ajudar no resfriamento, só devendo desligá-lo imediatamente caso haja vapor ou líquido vazando.

<details><summary>Ver resposta</summary>

Se a luz de temperatura no painel do seu **Nissan Kicks** acender (ícone de um termômetro na água na cor vermelha) ou você notar vapor/fumaça saindo do capô, siga imediatamente estes passos para evitar danos graves (e caros) ao motor:

---

**1. Pare o carro com segurança**
* **Desligue o ar-condicionado imediatamente:** Isso reduz a carga sobre o motor.
* *(Opcional)* Se for seguro até parar, **ligue o ar quente no máximo:** Isso ajuda a dissipar um pouco do calor do motor para a cabine.
* Sinalize e pare o veículo em um local plano e seguro, fora do fluxo de trânsito.
* **Desligue o motor** e puxe o freio de estacionamento.

---

**2. O que NÃO fazer (Muito Importante!)**
* **NUNCA abra a tampa do reservatório de expansão (água do radiador) com o motor quente.** O sistema está sob alta pressão e o líquido fervente pode espirrar, causando queimaduras graves.
* **NÃO jogue água fria sobre o motor quente.** O choque térmico pode trincar o bloco do motor ou o cabeçote.

---

**3. Deixe o motor esfriar**
* Se não houver vapor visível, abra a alavanca do capô por dentro do carro, mas espere alguns minutos antes de levantá-lo totalmente.
* Espere pelo menos **30 a 45 minutos** até que o motor e o compartimento estejam mornos ao toque.

---

**4. Verificação visual (após esfriar)**
* **Nível do fluido de arrefecimento:** Olhe o reservatório plástico transparente. O líquido deve estar entre as marcas "MIN" e "MAX".
* **Vazamentos:** Olhe por baixo do carro para ver se há poças de líquido colorido (geralmente azul ou verde, dependendo do aditivo da Nissan) e verifique se há mangueiras rompidas.
* **Ventoinha:** Se possível, observe se a ventoinha do radiador está girando (quando o motor estava ligado).

---

**5. O que fazer a seguir?**
* **Se o reservatório estiver completamente seco ou houver vazamento evidente:** **Não ligue o carro.** Chame um guincho (pelo seguro ou assistência Nissan Way Assistance) e leve o carro a uma concessionária ou mecânico de confiança.
* **Se o nível estiver um pouco baixo (e sem vazamento aparente):** Complete com o líquido de arrefecimento adequado ou, em uma emergência extrema, com água (de preferência desmineralizada) até o nível MAX, feche bem a tampa e vá **direto** ao mecânico mais próximo, monitorando o painel. Se a luz voltar a acender, pare imediatamente.

> **Dica preventiva:** O Nissan Kicks utiliza fluido de arrefecimento de longa duração (Nissan Long Life Antifreeze/Coolant). Sempre faça as revisões no período correto para verificar mangueiras, bomba d'água e a válvula termostática.

</details>

**Com RAG: correta.** A resposta abrange todos os pontos essenciais descritos na referência: não continuar dirigindo, parar em local seguro, posicionar o câmbio em P ou N com motor ligado e freio acionado, desligar o ar-condicionado e ligar o aquecimento/ventilador no máximo com vidros abertos, cuidados ao abrir o capô e com a tampa do radiador, inspeção de vazamentos/correias/ventilador, verificação do nível do líquido após esfriar e encaminhamento a uma concessionária. Páginas recuperadas: 243 243 83 243 71.

<details><summary>Ver resposta</summary>

Caso o motor do veículo superaqueça, siga os procedimentos descritos no manual:

**Avisos e cuidados importantes:**
* Não continue dirigindo, pois isso poderá danificar o motor e até causar incêndio no veículo [pág. 243].
* Nunca remova a tampa do radiador com o motor ainda quente, sob risco de queimaduras graves por esguicho de água quente sob pressão [pág. 243].
* Nunca abra o capô do motor se houver vapor sendo expelido [pág. 243].

**Procedimento passo a passo:**
1. Conduza o veículo para um lugar seguro fora da estrada, acione o freio de estacionamento e mova a alavanca seletora para **P (Park)** (transmissão CVT) ou **N (Neutro)** (transmissão manual). **Não desligue o motor** [pág. 243].
2. Desligue o ar-condicionado. Abra todos os vidros, regule o seletor de temperatura para o aquecimento máximo e coloque o ventilador na velocidade máxima [pág. 243].
3. Saia do veículo. Antes de abrir o capô, inspecione e ouça se há vapor ou líquido de arrefecimento saindo do radiador. Se houver vapor ou líquido sendo liberado, desligue o motor. Só abra o capô quando não perceber mais nenhum vapor ou líquido de arrefecimento [pág. 243].
4. Abra o capô do motor (mantenha distância para não se queimar se houver liberação de vapor ou água) [pág. 243].
5. Inspecione visualmente as correias quanto a folga ou danos e verifique se o ventilador do radiador está funcionando. Não deve haver vazamentos pelo radiador ou mangueiras. Desligue o motor se houver vazamentos, correia da bomba de água frouxa/faltante ou se o ventilador do radiador não estiver funcionando (tome cuidado para mãos, cabelos, joias ou roupas não prenderem no ventilador ou correias) [pág. 243].
6. Após o motor esfriar, verifique o nível do líquido de arrefecimento no reservatório com o motor funcionando e adicione mais líquido se necessário. O veículo deverá ser levado para reparo em uma concessionária Nissan [pág. 243].

</details>

## 4. Como instalar uma cadeirinha infantil usando as ancoragens ISOFIX?

**Referência:** As ancoragens inferiores ficam na parte de baixo do encosto do banco traseiro, nas posições das extremidades (nunca na central). Encaixar as duas fixações da cadeirinha nelas, sem precisar do cinto do veículo, usar a cinta de retenção superior (ancoragem atrás do encosto) quando exigida, ajustar ou remover o apoio de cabeça se interferir e seguir o manual do fabricante.

**Páginas esperadas:** 34, 35, 36, 37, 38, 39, 40

**Sem RAG: correta.** A resposta contempla todos os pontos essenciais da referência: indica as ancoragens inferiores nas extremidades do banco traseiro (e nunca na central), o encaixe das fixações, o uso da ancoragem superior atrás do encosto quando aplicável, o ajuste ou remoção do apoio de cabeça em caso de interferência e a orientação de seguir o manual do fabricante, sem trazer contradições.

<details><summary>Ver resposta</summary>

Instalar uma cadeirinha infantil com o sistema **ISOFIX** no Nissan Kicks é um processo simples, seguro e rápido. O Kicks possui pontos de fixação ISOFIX nas duas posições laterais do banco traseiro (não disponível no assento central).

Abaixo está o passo a passo para a instalação correta:

---

**Passo a passo para a instalação:**

**1. Localize os pontos de ancoragem inferiores (ISOFIX)**
* No banco traseiro (lado esquerdo ou direito), procure pelas pequenas etiquetas ou botões plásticos com o símbolo de uma criança na cadeirinha, localizados na junção entre o encosto e o assento do banco.
* As barras metálicas de fixação ficam logo abaixo dessas marcações, na fresta do banco.

**2. Prepare a cadeirinha e o banco do carro**
* Ajuste ou remova o apoio de cabeça do banco do Kicks caso ele empurre a cadeirinha para a frente, impedindo que ela fique totalmente encostada no banco.
* Estenda totalmente os conectores ISOFIX da própria cadeirinha (consulte o manual da sua cadeirinha sobre como destravar/alongar as hastes).

**3. Conecte as garras inferiores**
* Alinhe os conectores da cadeirinha com as barras metálicas do Kicks.
* Empurre a cadeirinha com firmeza contra o encosto até ouvir um **"clique"** característico em ambos os lados.
* **Verificação visual:** A maioria das cadeirinhas possui indicadores coloridos na lateral das travas que mudam de **vermelho para verde** quando o encaixe está correto e travado.

**4. Instale a ancoragem superior (*Top Tether*) — se aplicável**
* A maioria das cadeirinhas voltadas para a frente exige o uso da fita superior (*Top Tether*) para evitar que a cadeirinha incline para a frente em colisões:
  1. Passe a fita por cima do encosto do banco (ou entre as hastes do apoio de cabeça).
  2. O ponto de ancoragem no Nissan Kicks fica **na parte de trás do encosto do banco traseiro** (visível abrindo o porta-malas).
  3. Prenda o gancho da fita nessa ancoragem e puxe para tensionar bem, até que o indicador da fita (se houver) fique verde ou a fita fique completamente esticada.
*(Nota: Se a sua cadeirinha usar perna de apoio ao invés de Top Tether, basta ajustar a haste até que ela apoie firmemente no assoalho do carro).*

**5. Faça o teste de firmeza (Segurança)**
* Segure a base da cadeirinha perto dos pontos de fixação e balance-a com força para os lados e para a frente.
* A cadeirinha **não deve se mover mais do que cerca de 2 centímetros** para nenhuma direção. Se estiver frouxa, empurre-a com mais força contra o encosto do banco traseiro para ajustar o aperto dos trilhos.

---

**Dica de segurança:** Consulte sempre o manual do proprietário do seu Nissan Kicks e o manual específico da sua cadeirinha, pois o grupo de peso e a orientação (voltada para trás ou para frente) variam de acordo com a idade e o tamanho da criança.

</details>

**Com RAG: correta.** A resposta contempla todos os pontos essenciais da referência: indica a localização das ancoragens nas extremidades (proibindo a posição central), a fixação das travas inferiores, o uso da cinta de retenção superior quando aplicável, o ajuste/remoção do apoio de cabeça e a recomendação de seguir as instruções do fabricante, sem apresentar contradições. Páginas recuperadas: 36 38 34 37 34.

<details><summary>Ver resposta</summary>

Para instalar o sistema de proteção infantil usando as ancoragens ISOFIX/LATCH/I-SIZE, siga as instruções do manual de acordo com a orientação da cadeirinha e as recomendações de segurança:

**Cuidados prévios e localização:**
* Os pontos de ancoragem estão localizados na parte traseira do assento, perto do encosto do banco traseiro (nas extremidades; nunca instale na posição central traseira usando o ISOFIX) [pág. 34]. Há etiquetas no encosto para ajudar na localização [pág. 34].
* Inspecione as ancoragens inferiores com os dedos para certificar-se de que não há obstruções, como o tecido do cinto de segurança ou o material do assento [pág. 36].

---

**1. Sistema voltado para frente:**
1. **Posicione** o sistema de proteção infantil no banco traseiro (siga sempre as instruções do fabricante) [pág. 36].
2. **Prenda as fixações:** Posicione as fixações da ancoragem nas ancoragens inferiores do sistema ISOFIX/LATCH/I-SIZE e certifique-se de que estejam posicionadas adequadamente [pág. 37]. 
   * Se o sistema for equipado com uma cinta de retenção, posicione-a e fixe-a no respectivo ponto de ancoragem da cinta [pág. 37].
3. **Encosto e apoio de cabeça:** A parte traseira do sistema de proteção infantil deve ser posicionada contra o encosto do banco [pág. 37]. Se necessário, ajuste ou remova o apoio para cabeça para o posicionamento correto (guarde-o em local seguro e reinstale-o se a cadeirinha for removida) [pág. 34, pág. 37].

---

**2. Sistema voltado para trás:**
1. **Posicione** o sistema de proteção infantil no banco traseiro, sempre seguindo as instruções do fabricante [pág. 38].
2. **Prenda as fixações:** Posicione os ganchos de fixação nas ancoragens inferiores do sistema ISOFIX/LATCH/I-SIZE e certifique-se de que estejam posicionados adequadamente nas ancoragens inferiores [pág. 38].

</details>

## 5. Posso levar uma criança no banco da frente? Dá para desativar o airbag?

**Referência:** Não é possível desativar o airbag do passageiro dianteiro. Crianças menores de 10 anos que não atingiram 1,45 m devem usar o banco traseiro; a Nissan veda o uso de dispositivo de retenção no banco dianteiro mesmo quando a lei permitiria.

**Páginas esperadas:** 23, 24

**Sem RAG: parcial.** A resposta acerta ao informar que não é possível desativar o airbag do passageiro dianteiro e cita corretamente o limite de 10 anos e 1,45 m. No entanto, contradiz a referência ao sugerir que é permitido transportar crianças em dispositivo de retenção no banco da frente em situações de exceção da lei, enquanto o manual da Nissan veda expressamente o uso de dispositivos de retenção no banco dianteiro mesmo quando a lei permitiria.

<details><summary>Ver resposta</summary>

Em relação ao Nissan Kicks e à legislação brasileira de trânsito, aqui estão as respostas diretas para as suas dúvidas:

---

**1. Dá para desativar o airbag do passageiro no Nissan Kicks?**
**Não.** O Nissan Kicks vendido no Brasil **não possui** a chave ou botão para desativação manual do airbag frontal do passageiro (recurso que é comum em alguns carros europeus, por exemplo). O airbag fica sempre ativo.

---

**2. Posso levar uma criança no banco da frente?**
**Pela regra geral, NÃO.** 
De acordo com o Código de Trânsito Brasileiro (CTB) e as resoluções do CONTRAN:
* Crianças com **menos de 10 anos** que **não tenham atingido 1,45 m de altura** devem ser transportadas **obrigatoriamente no banco traseiro**, utilizando o dispositivo de retenção adequado à sua idade e peso (bebê conforto, cadeirinha ou assento de elevação).

****Exceções em que a criança PODE ir na frente:****
A lei só permite uma criança menor de 10 anos no banco da frente nas seguintes situações excepcionais:
1. Se o banco traseiro já estiver **totalmente ocupado por outras crianças** menores de 10 anos (neste caso, a de maior estatura pode ir na frente, no seu dispositivo adequado).
2. Se o carro só tivesse cintos de dois pontos (abdominais) atrás e de três pontos na frente (o que *não* se aplica ao Kicks, pois todos os cintos traseiros são de 3 pontos).

---

**⚠️ ALERTA DE SEGURANÇA CRÍTICO:**
Como o **Nissan Kicks não permite desligar o airbag**:

* **NUNCA instale um "bebê conforto" (virado para trás) no banco da frente.** Se o airbag inflar em uma colisão, ele atingirá as costas da cadeirinha com força extrema, o que pode ser fatal para o bebê.
* Se você se enquadrar na exceção legal e precisar levar uma criança no banco da frente (usando a cadeirinha virada para a frente ou o assento de elevação):
  1. Use o cinto de 3 pontos corretamente fixado.
  2. **Recue o banco do passageiro totalmente para trás** (o mais longe possível do painel), minimizando o impacto do airbag em caso de abertura.

</details>

**Com RAG: correta.** A resposta aborda com precisão todos os pontos essenciais da referência: esclarece que não é possível desativar o airbag do passageiro e que a Nissan veda o uso de dispositivos de retenção para crianças menores de 10 anos que não tenham atingido 1,45 m no banco dianteiro, sem apresentar contradições. Páginas recuperadas: 24 24 49 50 24.

<details><summary>Ver resposta</summary>

Com base no manual:

* **Dá para desativar o airbag?**
  **Não.** O manual informa expressamente a **impossibilidade de desativar o airbag do banco dianteiro direito** [pág. 24].

* **Posso levar uma criança no banco da frente?**
  * A Nissan **veda** o uso de dispositivo de retenção para crianças menores de 10 anos que não tenham atingido 1,45 m no banco dianteiro (mesmo se a lotação do banco traseiro estiver esgotada por outras crianças), devido à impossibilidade de desativar o airbag, recomendando que utilizem apenas o banco traseiro [pág. 24].
  * O manual também alerta: **"Nunca instale um sistema de proteção infantil no banco dianteiro"**, pois o acionamento do air bag pode causar ferimentos graves ou matar a criança, recomendando que crianças sejam sempre transportadas no banco traseiro [pág. 49].
  * O transporte no banco dianteiro de criança menor de dez anos só é mencionado quando ela já tiver atingido 1,45 m de altura ou caso a quantidade de crianças exceda a lotação do banco traseiro (com regras de recuo máximo do banco), mas com a proibição expressa da Nissan quanto ao uso do dispositivo de retenção por conta do risco do airbag [pág. 24].

</details>

## 6. Como troco a bateria da chave canivete?

**Referência:** Abrir o controle com uma chave de fenda pequena na abertura, girando para separar as duas partes (com um pano para proteger). Colocar uma bateria CR2032 ou equivalente com o lado + voltado para o lado inferior do alojamento, sem tocar no circuito. Fechar e testar os botões.

**Páginas esperadas:** 271

**Sem RAG: parcial.** A resposta explica corretamente a maior parte do procedimento para abrir, trocar a bateria e testar a chave. Contudo, contradiz a referência ao sugerir que o polo positivo (+) geralmente fica virado para cima, enquanto o manual especifica que o lado (+) deve ficar voltado para a parte inferior do alojamento.

<details><summary>Ver resposta</summary>

Trocar a bateria da chave canivete do Nissan Kicks (geralmente presente nas versões de entrada, como a Sense ou Active) é um processo simples que você pode fazer em casa.

**O que você vai precisar:**
* **Bateria nova:** A maioria das chaves usa o modelo **CR2032** (o mais comum no Kicks) ou **CR2025**. Para garantir, veja a numeração gravada na bateria antiga antes de comprar.
* **Ferramenta:** Uma chave de fenda de ponta fina (ou uma moeda pequena/ferramenta plástica).

---

**Passo a passo para a troca:**

1. **Abra a lâmina:**
   Pressione o botão para ejetar a lâmina metálica (como se fosse ligar o carro).

2. **Localize o encaixe de abertura:**
   Olhe dentro do vão de onde a lâmina saiu. Você notará uma pequena fenda ou divisão entre as duas metades plásticas da carcaça.

3. **Abra a carcaça:**
   * Insira a ponta da chave de fenda nessa ranhura. *(Dica: envolva a ponta da chave de fenda com um pedaço de pano ou fita para não arranhar o plástico).*
   * Faça um movimento suave de alavanca para separar as duas partes até que a tampa desencaixe.

4. **Remova a bateria antiga:**
   * Com o auxílio da ponta da chave ou da unha, retire a bateria fraca.
   * **Importante:** Observe a posição dos polos (+ e -). Na maioria das vezes, o lado positivo (+) fica virado para cima.

5. **Instale a bateria nova:**
   * Encaixe a nova bateria na mesma posição da anterior.
   * *Evite segurar a bateria nova pelas duas faces com os dedos desprotegidos (segure pelas bordas), pois a oleosidade da pele pode reduzir a vida útil dela.*

6. **Feche a chave:**
   Alinhe as duas metades da carcaça e pressione com os dedos pelas bordas até ouvir os estalos (*cliques*) indicando que travou completamente.

7. **Faça o teste:**
   Vá até o carro e teste os botões de travar e destravar as portas. Geralmente não é necessário reprogramar a chave após uma troca rápida de bateria.

---
*Nota: Se a sua chave for a presencial (a oval/redonda que você não precisa encaixar na ignição), o procedimento é similar, mas você precisará retirar a lâmina de emergência na parte traseira destravando uma pequena lingueta antes de abrir a carcaça.*

</details>

**Com RAG: correta.** A resposta apresenta todos os passos e detalhes essenciais presentes na referência (ferramenta com proteção, modelo da bateria, orientação dos polos, cuidado com o circuito interno e verificação final), sem contradições. Páginas recuperadas: 271 272 119 272 252.

<details><summary>Ver resposta</summary>

Para substituir a bateria da Chave Canivete Nissan, siga os seguintes procedimentos [pág. 271]:

1. Insira uma chave de fenda pequena na abertura A e gire-a para separar a parte superior da parte inferior (utilize um pano para proteger a cobertura) [pág. 271].
2. Substitua a bateria por uma nova (bateria recomendada: CR2032 ou equivalente) [pág. 271]:
   - Não toque no circuito interno ou nos terminais, pois isso pode causar uma falha [pág. 271].
   - Certifique-se de que o lado positivo (+) esteja voltado para o lado inferior do alojamento B [pág. 271].
3. Feche a tampa corretamente [pág. 271].
4. Acione os botões e verifique suas funções [pág. 271].

*Nota: Se precisar de assistência para a substituição, entre em contato com uma concessionária Nissan [pág. 271].*

</details>

## 7. Como conectar meu celular por Bluetooth?

**Referência:** O manual não traz o passo a passo de pareamento. Diz apenas que é preciso configurar uma conexão sem fio entre o aparelho e o módulo Bluetooth do veículo e que o procedimento varia conforme o aparelho.

**Páginas esperadas:** 172, 173, 174

**Sem RAG: incorreta.** A resposta não traz as informações essenciais da referência, que destacam que o manual não fornece um passo a passo detalhado, informando apenas a necessidade de configurar uma conexão sem fio entre o aparelho e o módulo Bluetooth do veículo e ressaltando que o procedimento varia conforme o aparelho.

<details><summary>Ver resposta</summary>

Conectar o celular via Bluetooth na central multimídia do **Nissan Kicks** (sistema NissanConnect) é um processo simples e rápido. 

Por motivos de segurança, **faça o procedimento com o carro parado** (em "P" no automático ou ponto morto com o freio de mão puxado).

Siga o passo a passo abaixo:

---

**Passo a passo para conexão:**

1. **No seu celular:**
   * Ligue o **Bluetooth**.
   * Mantenha o celular na tela de configurações de Bluetooth para que ele fique visível.

2. **Na central multimídia do Kicks:**
   * Ligue o carro ou coloque a ignição no modo "Acessórios" (sem pisar no freio, aperte o botão Start).
   * Na tela inicial, toque no ícone de **Configurações** (ou no botão físico **Menu / Config**, dependendo do ano do seu modelo).
   * Selecione a opção **Conexões** (ou **Bluetooth**).
   * Toque em **Adicionar Novo** (ou "Parear novo dispositivo").

3. **Fazendo o pareamento:**
   * O sistema do carro começará a buscar dispositivos ou exibirá o nome do veículo (geralmente aparece como **MY-CAR** ou **NissanConnect**).
   * **No seu celular**, procure pelo nome do carro na lista de "Dispositivos disponíveis" e toque nele.
   * Um **código PIN de 6 dígitos** aparecerá na tela do carro e no celular. Verifique se os números coincidem.
   * Toque em **Parear** (ou "Confirmar") em ambos os aparelhos.

4. **Permissões finais:**
   * O celular perguntará se você permite o acesso à sua **agenda de contatos** e **histórico de chamadas**. Selecione **Permitir** (isso facilita fazer ligações pelos comandos do volante ou por voz).

---

**Dicas extras:**
* **Áudio e Chamadas:** Após conectado, você pode ouvir suas músicas (Spotify, Deezer, etc.) selecionando a fonte **"Bluetooth Audio"** na multimídia.
* **Android Auto / Apple CarPlay:** Vale lembrar que, na maioria das versões do Nissan Kicks, o espelhamento de mapas (Waze/Google Maps) via Android Auto ou Apple CarPlay exige o uso do **cabo USB original** conectado na entrada do painel, embora as versões mais recentes (topo de linha) já contem com CarPlay sem fio.

</details>

**Com RAG: correta.** A resposta abrange com precisão todos os pontos essenciais da referência, informando que o manual não detalha o passo a passo, que deve ser configurada uma conexão sem fio entre o aparelho e o veículo e que o procedimento varia de acordo com o aparelho celular, sem apresentar contradições. Páginas recuperadas: 172 172 174 168 208.

<details><summary>Ver resposta</summary>

Não encontrei nos trechos fornecidos o procedimento passo a passo de como conectar o celular por Bluetooth. 

As únicas informações presentes mencionam apenas que é necessário configurar uma conexão sem fio entre o dispositivo e o módulo do veículo, que o procedimento varia conforme o aparelho [pág. 172], e que detalhes adicionais do funcionamento devem ser consultados no manual do sistema de áudio em separado [pág. 168].

</details>

## 8. Como substituir um fusível queimado?

**Referência:** Desligar a ignição e o farol, abrir a tampa da caixa de fusíveis (no lado do motorista do painel ou no compartimento do motor), localizar o fusível, removê-lo com o extrator e colocar um de mesma amperagem. Se o novo também queimar, procurar uma concessionária Nissan.

**Páginas esperadas:** 269, 270

**Sem RAG: correta.** A resposta abrange todos os pontos essenciais presentes na referência: desligar a ignição e os faróis/acessórios, localização e abertura das caixas de fusíveis (painel e compartimento do motor), utilização do extrator para remoção, substituição por outro fusível de mesma amperagem e recomendação de procurar a concessionária Nissan caso o novo fusível volte a queimar.

<details><summary>Ver resposta</summary>

Substituir um fusível queimado no **Nissan Kicks** é um procedimento simples e você mesmo pode fazer seguindo o passo a passo abaixo:

---

**Passo a Passo para a Substituição**

**1. Segurança em primeiro lugar**
* Desligue totalmente a ignição do veículo (botão Start/Stop em "OFF").
* Puxe o freio de estacionamento.
* Desligue todos os acessórios elétricos (faróis, ar-condicionado, multimídia, etc.).

**2. Localize a caixa de fusíveis correta**
O Nissan Kicks possui duas caixas de fusíveis principais:
* **Caixa Interna (Painel):** Fica à esquerda do volante, na parte inferior do painel. Há uma pequena tampa que você pode puxar cuidadosamente com os dedos para abrir.
* **Caixa Externa (Cofre do motor):** Fica no compartimento do motor, geralmente próxima à bateria. Para abrir, pressione as travas plásticas laterais da tampa e levante.

**3. Identifique o fusível correspondente**
* No verso da tampa plástica que você removeu (ou no **Manual do Proprietário**), há um diagrama mostrando a função e a amperagem de cada fusível (ex.: *Audio, 12V Outlet, Horn, Stop Lamp*).
* Localize o número ou a posição do fusível referente ao item que parou de funcionar.

**4. Retire e examine o fusível**
* Dentro da própria caixa de fusíveis (geralmente na do cofre do motor), há uma **pinça/extrator de plástico branca**. Use-a para puxar o fusível suspeito para fora.
* Olhe contra a luz: se o **filamento metálico curvo no interior do fusível estiver partido** ou com marcas escuras de queimado, ele precisa ser trocado.

**5. Coloque o novo fusível**
* **Atenção:** Substitua-o **obrigatoriamente por outro de mesma amperagem e cor** (o valor vem gravado em cima do fusível, ex.: 10A, 15A, 20A).
* O Kicks costuma ter alguns fusíveis de reserva (*spare*) dentro da própria caixa. Se não tiver, compre um com as mesmas especificações.
* Encaixe o novo fusível no lugar com os dedos até que fique firme.

**6. Teste e finalize**
* Guarde o extrator de fusíveis de volta no encaixe dele.
* Recoloque a tampa da caixa de fusíveis com cuidado.
* Ligue a ignição e teste se o item que não funcionava voltou a operar normalmente.

---

**⚠️ Cuidados Importantes:**
* **Nunca use fusíveis com amperagem maior** que a especificada, pois isso pode superaquecer a fiação e causar um incêndio no veículo.
* **Nunca use arames, papel-alumínio ou gambiarras** no lugar do fusível.
* Se você trocar o fusível e ele **queimar novamente logo em seguida**, não insista. Isso indica um curto-circuito na fiação, e o carro deve ser levado a uma concessionária Nissan ou a um autoelétrico de confiança.

</details>

**Com RAG: correta.** A resposta contempla todos os pontos essenciais da referência: desligar a ignição e os faróis, localização das caixas de fusíveis (painel no lado do motorista e compartimento do motor), utilização do extrator de fusível, substituição por fusível de mesma especificação/amperagem e orientação de procurar uma concessionária Nissan caso o novo fusível volte a queimar. Páginas recuperadas: 269 270 270 271 269.

<details><summary>Ver resposta</summary>

A substituição de um fusível queimado depende de onde ele está localizado:

**Compartimento do motor**
1. Certifique-se de que o interruptor de ignição* e o interruptor do farol estejam na posição "OFF" [pág. 269].
2. Abra o capô do motor [pág. 269].
3. Remova a tampa da caixa de fusíveis, empurrando as alças e levantando a tampa para cima [pág. 269].
4. Remova o fusível com o extrator de fusíveis (o extrator está localizado na caixa de fusíveis do compartimento de passageiros) [pág. 269].
5. Caso o fusível esteja queimado, substitua-o por um fusível novo [pág. 270].
6. Caso o fusível novo queime também, faça a verificação e o reparo do sistema elétrico numa concessionária Nissan [pág. 270].

---

**Compartimento de passageiros**
*(A caixa de fusíveis está localizada no lado do motorista do painel de instrumentos [pág. 270])*
1. Certifique-se de que o interruptor de ignição* e o interruptor do farol estejam na posição “OFF” [pág. 270].
2. Remova a tampa da caixa de fusíveis utilizando uma ferramenta apropriada. Use um pano na ponta da ferramenta para não danificar a borda da tampa [pág. 270].
3. Localize o fusível que precisa ser substituído [pág. 270].
4. Remova o fusível com o extrator de fusíveis [pág. 270].
5. Caso o fusível esteja queimado, efetue a substituição por um fusível novo [pág. 271].
6. Empurre a tampa da caixa de fusíveis para instalá-la [pág. 271].
*(Se o novo fusível queimar também, faça a verificação e o reparo numa concessionária Nissan [pág. 271]).*

---

**Cuidados importantes:**
* Ao instalar, certifique-se de encaixar o fusível corretamente na caixa de fusíveis [pág. 269].
* **CUIDADO:** Nunca use um fusível com uma especificação de amperagem mais alta ou mais baixa do que a especificada na tampa da caixa de fusíveis, pois isso poderá danificar o sistema elétrico ou causar um incêndio [pág. 269, 270].

*\*se equipado* [pág. 269, 270]

</details>

## 9. Posso rebocar o carro? Que cuidados devo ter?

**Referência:** Sim. A Nissan recomenda rebocar com as rodas dianteiras fora do solo ou em caminhão plataforma. Modelos CVT não devem ser rebocados com as rodas dianteiras no chão. Fixar correntes de segurança e nunca ficar dentro ou debaixo do veículo rebocado.

**Páginas esperadas:** 244

**Sem RAG: parcial.** A resposta explica corretamente as formas permitidas de reboque (caminhão plataforma ou com rodas dianteiras suspensas) e a restrição dos modelos CVT. No entanto, é classificada como parcial por omitir cuidados essenciais citados na referência: a fixação de correntes de segurança e a advertência de nunca ficar dentro ou debaixo do veículo rebocado.

<details><summary>Ver resposta</summary>

**Sim, o Nissan Kicks pode ser rebocado**, mas **exige cuidados extremos**. 

A imensa maioria dos modelos do Kicks é equipada com **câmbio automático CVT e tração dianteira**. Rebocar o carro de forma incorreta pode **destruir a transmissão**, gerando um prejuízo enorme (que não é coberto pela garantia).

Abaixo estão as orientações oficiais do manual da Nissan:

---

**1. Como o Kicks DEVE ser rebocado (Métodos Permitidos)**

* **Caminhão Guincho Plataforma (O ÚNICO 100% RECOMENDADO):**
  O carro deve ser transportado com **todas as quatro rodas em cima da prancha**. Esse é o método oficial e mais seguro exigido pela Nissan.
* **Guincho de Levantamento (Com as rodas dianteiras suspensas):**
  Se a plataforma não estiver disponível, o carro só pode ser rebocado se as **rodas dianteiras (que têm a tração) ficarem totalmente erguidas do chão** (ou apoiadas em um carrinho/dolly). As rodas traseiras podem rodar no asfalto, desde que o freio de estacionamento esteja liberado.

---

**2. O que NUNCA fazer (Proibido)**

* **NUNCA reboque com as 4 rodas no chão (usando corda, cinta ou cambão):**
  Como o motor está desligado, a bomba de óleo do câmbio CVT não funciona. Se as rodas dianteiras girarem, o atrito interno vai queimar e fundir a transmissão em poucos quilômetros.
* **NUNCA reboque de ré com a traseira erguida e as rodas dianteiras no chão:**
  Isso causará danos imediatos e graves ao câmbio.

---

**3. Principais Cuidados ao Chamar o Guincho**

1. **Avisar a seguradora/guincho:** Sempre informe com antecedência: *"É um Nissan Kicks automático, preciso de guincho tipo plataforma (prancha)."*
2. **Posição Neutro (N):** Para puxar o carro para cima da rampa da plataforma, o câmbio deve estar em **N (Neutro)**. 
   * *Se o carro estiver sem bateria/pane elétrica:* Existe uma ranhura perto da alavanca de câmbio (Shift Lock) onde você insere uma chave ou chave de fenda para destravar a alavanca de "P" para "N".
3. **Freio de estacionamento:** Certifique-se de que o freio de mão (manual ou eletrônico) está completamente desativado ao movimentar o carro.
4. **Olhal de reboque (Gancho):** No porta-malas (junto ao estepe), há um gancho de metal rosqueável. Ele deve ser rosqueado na abertura do para-choque dianteiro (removendo a tampinha plástica). **Atenção:** Esse gancho serve *apenas* para puxar o carro em linha reta para cima da prancha do guincho, nunca para puxar o carro por quilômetros na rua.

</details>

**Com RAG: correta.** A resposta abrange todos os pontos essenciais da referência: confirma que o carro pode ser rebocado, cita a recomendação de usar plataforma ou manter as rodas dianteiras suspensas, destaca a proibição para modelos CVT de rebocar com rodas dianteiras no chão, menciona o uso de correntes de segurança e o cuidado de nunca ficar dentro ou debaixo do veículo rebocado. Páginas recuperadas: 244 244 243 319 223.

<details><summary>Ver resposta</summary>

Sim, o veículo pode ser rebocado. A Nissan recomenda que o reboque seja realizado por um operador de serviço profissional e que o veículo seja transportado com as rodas de direção (dianteiras) fora do solo ou colocado sobre um caminhão plataforma [pág. 243, 244].

Os cuidados descritos no manual são:

**Cuidados gerais e de segurança:**
* Obedeça às legislações locais relacionadas ao reboque [pág. 243].
* Nunca viaje dentro de um veículo que está sendo rebocado e nunca permaneça debaixo de um veículo levantado pelo guincho do caminhão reboque [pág. 244].
* Certifique-se de que a transmissão, eixos, sistema de direção e conjunto motriz estejam em boas condições. Se alguma unidade estiver danificada, deve-se usar uma carreta de reboque para veículos ou caminhão plataforma [pág. 244].
* Sempre fixe correntes de segurança antes de rebocar [pág. 244].
* O carrinho de reboque DEVE ser colocado sob as rodas de tração do veículo e as recomendações do fabricante do produto devem ser seguidas [pág. 223].

**Para modelos com transmissão continuamente variável (CVT):**
* Nunca reboque com as rodas dianteiras ou com as quatro rodas em contato com o chão (seja de frente ou de ré), pois isso pode causar danos graves e caros à transmissão [pág. 244].
* Se precisar rebocar com as rodas traseiras suspensas, use sempre uma carreta de reboque sob as rodas dianteiras [pág. 244].
* Ao rebocar com as quatro rodas na carreta de reboque: coloque a ignição na posição OFF, mantenha o volante na posição reta com uma corda ou dispositivo similar (nunca trave na posição LOCK para não danificar a trava de direção) e coloque a alavanca seletora em N (Neutro) [pág. 244].
* Ao rebocar com as quatro rodas no chão (sem usar carretas): sempre libere o freio de estacionamento [pág. 244].

**Para modelos com transmissão manual (se equipado):**
* Sempre reboque com a transmissão manual na posição neutro [pág. 223].
* A cada 805 km de reboque, ligue o motor e deixe-o em marcha lenta em ponto neutro por dois minutos para evitar danos nas peças internas da transmissão [pág. 223].

</details>

## 10. Como limpar e trocar as palhetas do limpador de para-brisa?

**Referência:** Limpar o para-brisa e as palhetas com solução de limpeza ou detergente neutro e enxaguar. Para trocar: levantar o braço, levantar a aba de liberação, mover a palheta para baixo e remover, instalar a nova, travar a aba até ouvir o clique e voltar o braço à posição original.

**Páginas esperadas:** 267, 268

**Sem RAG: correta.** A resposta contempla todos os pontos essenciais da referência: orienta a limpeza do vidro e das palhetas com detergente neutro e descreve o procedimento de troca completo (levantar o braço, destravar/soltar a lingueta, deslizar a palheta para baixo para remover, encaixar a nova até ouvir o clique e retornar o braço ao vidro). As informações adicionais fornecidas não contradizem a referência.

<details><summary>Ver resposta</summary>

Cuidar das palhetas do limpador de para-brisa do Nissan Kicks é fundamental para garantir boa visibilidade e segurança. O processo de limpeza e troca é simples e você mesmo pode fazer em casa.

Confira o passo a passo:

---

**1. Como Limpar as Palhetas**
A limpeza frequente (a cada 15 dias ou na lavagem do carro) prolonga a vida útil da borracha e evita riscos no vidro.

1. **Levante as hastes:** Puxe os braços do limpador para longe do para-brisa com cuidado.
2. **Use o produto correto:** Umedeça um pano de microfibra limpo com **água e detergente neutro** (ou um pouco de álcool isopropílico). 
   * *Atenção:* **Nunca** use querosene, gasolina, desengordurantes fortes ou silicone, pois ressecam e deterioram a borracha.
3. **Passe na lâmina de borracha:** Passe o pano ao longo da lâmina de borracha com cuidado até que o pano pare de sair preto com resíduos de fuligem e poeira.
4. **Limpe o vidro:** Aproveite para limpar muito bem a área do vidro onde as palhetas descansam, pois a sujeira acumulada ali volta para a borracha no primeiro uso.

---

**2. Como Trocar as Palhetas**

> **DICA DE OURO:** Antes de soltar a palheta velha, **coloque uma toalha grossa ou um papelão dobrado sobre o para-brisa**. Se o braço metálico escapar da sua mão sem a borracha, ele baterá no vidro e poderá trincá-lo.

****A) Palhetas Dianteiras****
A maioria das versões do Nissan Kicks utiliza o sistema de encaixe tipo **gancho (J-hook)** ou botão de trava rápida:

1. **Posição de manutenção (se necessário):** Em algumas versões do Kicks, para erguer o braço sem bater na borda do capô, desligue a ignição do carro e, em seguida, empurre a alavanca do limpador para cima duas vezes seguidas para que as palhetas fiquem paradas na posição vertical.
2. **Levante o braço** do limpador e gire a palheta velha para formar um "T" com o braço metálico.
3. **Solte a trava:** Procure uma pequena lingueta/trava plástica próxima ao encaixe. Pressione-a.
4. **Deslize a palheta:** Com a trava pressionada, empurre a palheta para baixo (em direção à base do vidro) para soltá-la do gancho metálico.
5. **Instale a nova:** Encaixe a nova palheta no gancho e puxe-a para cima até ouvir um **"clique"** característico da trava.
6. Repita o processo do outro lado e apoie os braços suavemente de volta no vidro.

****B) Palheta Traseira****
1. Levante o braço do limpador traseiro.
2. Gire a palheta velha para fora (inclinando-a) até que ela destrave do pino central do braço.
3. Pegue a palheta nova, alinhe o pino central com o encaixe do braço e pressione firmemente até ouvir o clique de encaixe.
4. Volte o braço para a posição original no vidro traseiro.

---

**Tamanhos aproximados para o Nissan Kicks:**
* **Lado do motorista:** 26 polegadas (650 mm)
* **Lado do passageiro:** 14 polegadas (350 mm)
* **Traseira:** 12 polegadas (300 mm)

*Recomenda-se trocar as palhetas uma vez por ano ou assim que começarem a apresentar ruídos (trepidação), deixarem marcas/faixas de água ou falhas na limpeza.*

</details>

**Com RAG: correta.** A resposta abrange todos os pontos essenciais da referência para a limpeza (uso de solução de limpeza ou detergente neutro e enxágue) e substituição das palhetas (levantar o braço, levantar a aba de liberação, mover para baixo e remover, instalar a nova, travar com clique e retornar à posição original), sem contradições. Páginas recuperadas: 267 267 268 87 255.

<details><summary>Ver resposta</summary>

De acordo com o manual, os procedimentos são:

****Limpeza das palhetas****
* Limpe cada palheta passando um pano mergulhado em uma solução de limpeza ou detergente neutro [pág. 267].
* Enxágue a palheta com água limpa [pág. 267].
* Também é recomendado limpar a superfície externa do para-brisa com solução de limpeza ou detergente neutro (ele estará limpo quando não houver formação de gotas ao enxaguar) [pág. 267].
* Se, mesmo após a limpeza e o uso do limpador, o para-brisa não ficar limpo, as palhetas devem ser substituídas [pág. 267].

---

****Troca (substituição) das palhetas****
Para substituir as palhetas do limpador do para-brisa caso estejam gastas, siga o procedimento [pág. 267]:
1. Levante o braço do limpador afastando-o do para-brisa [pág. 267].
2. Levante a aba de liberação A [pág. 267].
3. Mova a palheta do limpador B para baixo e remova [pág. 267].
4. Instale a nova palheta no braço do limpador [pág. 267].
5. Empurre a aba de liberação para baixo até ouvir o clique de travamento [pág. 267].
6. Empurre o limpador para o para-brisa [pág. 267].

**Cuidados após a substituição [pág. 268]:**
* Retorne o braço do limpador à sua posição original para evitar que o conjunto seja danificado quando o capô do motor for aberto [pág. 268].
* Certifique-se de que as palhetas estejam em contato com o para-brisa para evitar danos aos braços causados pela pressão do vento [pág. 268].

*(Nota: caso seja necessário inspecionar ou substituir a palheta do limpador do vidro traseiro, se equipado, deve-se entrar em contato com uma concessionária Nissan [pág. 268]).*

</details>

## 11. Como verificar o nível do líquido de arrefecimento?

**Referência:** Com o motor frio, olhar o reservatório; se estiver abaixo da marca MIN, completar até MAX. Se o reservatório estiver vazio, verificar o radiador com o motor frio. Nunca abrir as tampas com o motor quente.

**Páginas esperadas:** 259, 260

**Sem RAG: parcial.** A resposta explica corretamente como verificar o reservatório com o motor frio, as marcas MIN e MAX e alerta para nunca abrir as tampas com o motor quente. Porém, é parcial pois omitiu a instrução essencial da referência sobre o que fazer caso o reservatório esteja vazio (verificar o radiador com o motor frio).

<details><summary>Ver resposta</summary>

Para verificar o nível do líquido de arrefecimento (fluido do radiador) do **Nissan Kicks**, siga o passo a passo abaixo com atenção, priorizando sempre a sua segurança:

---

**⚠️ **Aviso de Segurança Importante****
**NUNCA abra a tampa do reservatório ou faça essa verificação com o motor quente.** O sistema trabalha sob pressão e o líquido fervente pode espirrar, causando queimaduras graves. Faça a checagem com o **motor totalmente frio** (de preferência pela manhã, antes de ligar o carro).

---

****Passo a Passo:****

1. **Estacione em local plano:** Pare o carro em uma superfície nivelada e desligue o motor para garantir uma leitura precisa.
2. **Abra o capô:** 
   * Puxe a alavanca interna de liberação do capô (localizada abaixo do painel, do lado esquerdo do motorista).
   * Vá até a frente do carro, deslize a trava de segurança embaixo do capô com os dedos, levante-o e prenda a haste de sustentação.
3. **Localize o reservatório de expansão:**
   * É um reservatório de plástico branco/translúcido localizado no cofre do motor (geralmente do lado esquerdo de quem olha para o motor, próximo ao radiador).
   * O líquido original da Nissan costuma ter coloração **azul** (ou esverdeada).
4. **Verifique o nível visualmente:**
   * **Não é necessário abrir a tampa** apenas para checar.
   * Olhe na lateral do reservatório plástico: você verá duas marcas: **"MIN"** (Mínimo) e **"MAX"** (Máximo).
   * O nível do líquido deve estar **entre as marcas MIN e MAX** (idealmente mais próximo do MAX com o motor frio).

---

****O que fazer se o nível estiver baixo?****

* **Se estiver abaixo do "MIN":** Você precisará completar. Com o motor **frio**, desenrosque a tampa do reservatório lentamente.
* **Qual líquido usar?** O recomendado pela montadora é o aditivo original **Nissan Genuine Coolant** (ou aditivos equivalentes de base etilenoglicol de longa duração, já pré-diluídos com água desmineralizada). 
* **Atenção:** Evite usar água de torneira comum, pois o cloro e minerais oxidam o motor e danificam a bomba d'água.
* **Alerta:** Se você precisar completar o nível com muita frequência, leve o Kicks a uma oficina, pois o sistema de arrefecimento é selado e não deveria haver perda constante de líquido (indício de vazamento).

</details>

**Com RAG: correta.** A resposta abrange todos os pontos essenciais da referência: verificar o reservatório com o motor frio, completar até a marca MAX se estiver abaixo de MIN, verificar o radiador com motor frio caso o reservatório esteja vazio e nunca abrir as tampas com o motor quente. As informações complementares não contrariam a referência. Páginas recuperadas: 259 259 260 256 61.

<details><summary>Ver resposta</summary>

Para verificar o nível do líquido de arrefecimento do motor:

1. **Motor frio:** Faça a verificação no reservatório com o motor frio [pág. 256, 259].
2. **Nível no reservatório:** Certifique-se de que o nível do líquido esteja entre as marcas “MAX” e “MIN” [pág. 256]. Se estiver abaixo da marca MIN, adicione líquido de arrefecimento até o nível MAX [pág. 259].
3. **Caso o reservatório esteja vazio:** Verifique o nível no radiador (também com o motor frio). Se houver líquido insuficiente no radiador, abasteça-o até o bocal de abastecimento e abasteça também o reservatório até a marca MAX [pág. 259].
4. **Fechamento:** Certifique-se de que as tampas do radiador e do reservatório estejam apertadas [pág. 259].

*Atenção:* Nunca retire a tampa do radiador ou do reservatório com o motor quente, pois o fluido sob alta pressão pode causar queimaduras graves [pág. 259]. Caso o sistema requeira reabastecimento frequente, ele deve ser inspecionado em uma concessionária Nissan [pág. 259].

</details>

## 12. Onde encontro a pressão correta dos pneus?

**Referência:** Na etiqueta de especificação de carga e pressão dos pneus, na coluna central ou porta do motorista. A pressão deve ser verificada com os pneus frios.

**Páginas esperadas:** 276, 278, 280, 288

**Sem RAG: correta.** A resposta informa corretamente a localização da etiqueta com as especificações de pressão (coluna central/porta do motorista) e menciona a recomendação essencial de verificar com os pneus frios, sem contrariar a referência.

<details><summary>Ver resposta</summary>

Você pode encontrar a pressão correta dos pneus do **Nissan Kicks** em dois lugares principais:

1. **Na coluna da porta do motorista (Local mais fácil):**
   Ao abrir a porta do motorista, olhe para a coluna central do carro (batente da porta / coluna "B"). Há uma **etiqueta adesiva** com as especificações exatas de pressão para os pneus dianteiros e traseiros, considerando o carro vazio ou com carga máxima.

2. **No Manual do Proprietário:**
   No manual do veículo, consulte o índice na seção de **"Manutenção e faça você mesmo"** ou **"Dados técnicos / Pneus e rodas"**.

---

**Dicas importantes:**
* **Calibre sempre com os pneus frios:** O ideal é calibrar pela manhã ou após rodar no máximo 2 a 3 km até o posto, pois o calor do asfalto e da rodagem altera a pressão do ar interno.
* **Média comum:** Na maioria das versões do Nissan Kicks (aros 16 ou 17), a recomendação fica em torno de **32 ou 33 PSI**, mas confira sempre a etiqueta do seu veículo específico para ter certeza. Não se esqueça de calibrar o **estepe** periodicamente (geralmente exige uma pressão maior indicada na mesma etiqueta).

</details>

**Com RAG: parcial.** A resposta identifica corretamente onde encontrar a pressão correta (na etiqueta localizada na coluna central do lado do motorista), mas omite a informação complementar da referência de que a verificação deve ser feita com os pneus frios. Páginas recuperadas: 276 276 277 276 286.

<details><summary>Ver resposta</summary>

Você pode encontrar as especificações de pressão recomendada dos pneus:

* Na **etiqueta de especificação da pressão dos pneus** (ou etiqueta de certificação F.M.V.S.S./C.M.V.S.S. / etiqueta de especificação de carga e pressão dos pneus), que fica **afixada na coluna central do lado do motorista** [pág. 276].
* Na tabela de especificações de **Pressão dos Pneus** presente no manual [pág. 286].

</details>

## 13. Para que serve a luz de advertência do air bag e quando ela indica problema?

**Referência:** Ao ligar a ignição ela acende por cerca de 7 segundos e apaga, indicando sistema operante. Há problema se permanecer acesa, piscar ou não acender; os airbags e pré-tensionadores podem não funcionar e o carro deve ser levado a uma concessionária.

**Páginas esperadas:** 53, 54, 70, 71

**Sem RAG: correta.** A resposta abrange todos os pontos essenciais da referência: explica o funcionamento normal (acende por cerca de 7 segundos e apaga), as condições que indicam falha (permanecer acesa, piscar ou não acender), as consequências (airbags e pré-tensionadores podem não funcionar) e a recomendação de procurar uma concessionária Nissan, sem apresentar contradições.

<details><summary>Ver resposta</summary>

No Nissan Kicks, a luz de advertência do air bag (representada pelo ícone de um passageiro sentado com um círculo à frente, simbolizando a bolsa de ar) tem uma função crucial de segurança.

Veja para que ela serve e como identificar se há um defeito:

---

**1. Para que serve a luz de advertência?**
Ela serve para **monitorar constantemente o estado operacional do Sistema de Retenção Suplementar (SRS)**. Isso inclui:
* As bolsas dos airbags (frontais, laterais e de cortina, dependendo da versão);
* Os pré-tensionadores dos cintos de segurança;
* Os sensores de impacto e capotamento;
* O módulo eletrônico de controle e a fiação de todo o sistema.

**Funcionamento normal:** Ao girar a chave ou apertar o botão de partida para a posição **ON** (sem ligar o motor, ou ao dar a partida), a luz deve se acender por cerca de **7 segundos** (período em que o sistema faz um autodiagnóstico) e **apagar-se em seguida**. Isso indica que o sistema está operante e pronto para agir.

---

**2. Quando ela indica problema?**
A luz indica falha ou mau funcionamento no sistema de segurança se apresentar qualquer um destes três comportamentos:

1. **Permanecer acesa continuamente:** Se a luz não se apagar após os 7 segundos iniciais do autoteste.
2. **Não acender ao ligar o carro:** Se você colocar a ignição em ON e a luz sequer acender para o autoteste (o que indica que a própria lâmpada/circuito de aviso pode estar queimado ou desativado).
3. **Acender ou piscar com o carro em movimento:** Se a luz acender, começar a piscar ou oscilar enquanto você estiver dirigindo.

---

**Qual é o risco e o que fazer?**
Se a luz indicar problema, **o sistema de airbags e os pré-tensionadores dos cintos podem não inflar em um acidente**, deixando os ocupantes desprotegidos. 

* **O que fazer:** Leve o veículo o quanto antes a uma concessionária Nissan ou a uma oficina especializada com scanner automotivo para identificar o código de falha e realizar o reparo. Frequentemente, o problema pode estar ligado à cinta do volante (hard disk/clock spring), sensores de impacto, fiação sob os bancos (que pode se soltar ao mover o assento) ou falha na bateria.

</details>

**Com RAG: correta.** A resposta abrange todos os pontos essenciais da referência: explica o funcionamento normal (acende por cerca de 7 segundos e apaga, indicando sistema operante), detalha as condições que indicam problema (permanecer acesa, piscar ou não acender) e menciona o risco de os air bags e pré-tensionadores não funcionarem, sem apresentar contradições. Páginas recuperadas: 54 70 50 55 53.

<details><summary>Ver resposta</summary>

De acordo com os trechos fornecidos do manual:

**Para que serve:**
* A luz de advertência do air bag monitora os circuitos dos sistemas dos air bags, pré-tensionadores e todos os chicotes relacionados [pág. 54].
* Ela também serve como alerta após uma colisão, permanecendo acesa após o acionamento dos air bags e pré-tensionadores (a menos que esteja danificada) [pág. 55]. 
* Em funcionamento normal, ela se acende por cerca de 7 segundos ao colocar a ignição na posição ON (ou START) e depois se apaga para indicar que o sistema está operante [pág. 50, 53, 54, 70].

**Quando indica problema:**
A luz indica que os sistemas de air bag e do pré-tensionador necessitam de reparo/revisão se ocorrer qualquer uma das seguintes situações:
* A luz permanecer acesa após aproximadamente 7 segundos [pág. 54, 70];
* A luz piscar intermitentemente [pág. 54, 70];
* A luz não se acender em nenhum momento [pág. 54].

Se a luz estiver acesa, isso pode indicar que os sistemas do air bag frontal e/ou do pré-tensionador não funcionarão em caso de acidente [pág. 55].

</details>

## 14. A luz do TPMS acendeu, o que significa?

**Referência:** Pressão baixa em um ou mais pneus (ou falha do sistema, caso pisque por cerca de 1 minuto). Parar e calibrar com a pressão a frio da etiqueta, depois rodar acima de 25 km/h para a luz apagar. Se continuar acesa, pode haver pneu furado ou falha no TPMS.

**Páginas esperadas:** 67, 68, 236, 237

**Sem RAG: correta.** A resposta abrange todos os pontos essenciais da referência (pressão baixa, falha do sistema caso pisque por cerca de 1 minuto, parar e calibrar a frio conforme etiqueta e rodar acima de 25 km/h para apagar) de forma precisa e sem contradições.

<details><summary>Ver resposta</summary>

No **Nissan Kicks**, a luz do **TPMS** (*Tire Pressure Monitoring System* ou Sistema de Monitoramento de Pressão dos Pneus) é um indicador amarelo no painel com o desenho de um pneu em corte com um ponto de exclamação no centro (!). 

O significado exato depende de como a luz está se comportando:

---

**1. Luz acesa de forma contínua (fixa)**
* **O que significa:** Pelo menos **um dos pneus está com a pressão significativamente baixa** ou pode estar furado.
* **O que fazer:** 
  1. Pare o carro em local seguro e verifique visualmente se há algum pneu visivelmente murcho ou furado.
  2. Vá a um calibrador e calibre **todos os 4 pneus** (a frio, de preferência). 
  3. A pressão correta recomendada para o Kicks geralmente é informada em uma etiqueta na coluna da porta do motorista (varia entre 32 e 33 PSI, dependendo do ano/versão e carga).
  4. Depois de calibrar, dirija o carro por alguns minutos (em velocidade acima de 25 km/h) para que os sensores façam a leitura e a luz apague automaticamente.

---

**2. Luz piscando por cerca de 1 minuto e depois ficando fixa**
* **O que significa:** Indica um **mau funcionamento no próprio sistema TPMS**, e não necessariamente um pneu murcho.
* **Causas comuns:**
  * Bateria fraca ou defeito em um dos sensores de roda.
  * O estepe está sendo utilizado (o estepe do Kicks não possui sensor TPMS, logo o carro não reconhece a quarta roda).
  * Interferência eletrônica nos sensores.
* **O que fazer:** Se os pneus estiverem calibrados e a luz continuar piscando ao ligar o carro, é necessário levar a uma concessionária ou oficina com scanner para identificar qual sensor está com falha.

---

**Dica extra:** Mudanças bruscas de temperatura (dias muito frios) fazem o ar dentro do pneu contrair, o que pode reduzir a pressão e acender a luz pela manhã. Basta calibrar novamente para resolver.

</details>

**Com RAG: correta.** A resposta explica com precisão todos os significados indicados na referência para o acendimento da luz do TPMS (pressão baixa, falha do sistema caso pisque por cerca de 1 minuto e possibilidade de pneu furado ou falha persistente após calibragem), sem apresentar contradições. Páginas recuperadas: 67 179 68 67 179.

<details><summary>Ver resposta</summary>

De acordo com o manual, a luz do TPMS acesa pode significar:

1. **Baixa pressão nos pneus:** Se o veículo for conduzido com pressão baixa nos pneus, a luz do TPMS se acenderá acompanhada da mensagem "Pressão dos Pneus Baixa Recalibrar" no display de informações [pág. 67].
2. **Falha no sistema TPMS:** Se o TPMS não estiver funcionando corretamente, a luz do TPMS piscará por aproximadamente 1 minuto quando o interruptor de ignição for colocado na posição ON e permanecerá acesa após 1 minuto [pág. 67]. Isso também pode acontecer caso uma roda sem o TPMS seja instalada no veículo, como o pneu reserva [pág. 68].
3. **Pneu furado:** Se a luz permanecer acesa durante a condução e após calibrar a pressão dos pneus, pode significar que um pneu está furado ou que há uma falha no sistema TPMS [pág. 68].

</details>
