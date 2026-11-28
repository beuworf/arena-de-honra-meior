# Laboratório de rede do cooperativo

Mede o que o convidado vê numa rede ruim de celular (travadas e "teleportes" do outro jogador e dos inimigos) e o tráfego.

- `jitter.js [porta]`: proxy WebSocket entre o jogo e um servidor MQTT local (porta 8899) que imita 4G oscilando:
  atraso de `BASE` ms + até `JIT` ms aleatórios (sem trocar a ordem, como TCP) e, a cada poucos segundos, uma travada de
  `STALLMS` ms. Conta os bytes que sobem e descem (`curl http://127.0.0.1:8898/`).
- `tnet.js`: abre anfitrião e convidado no navegador, o anfitrião anda em círculo com 25 inimigos e o convidado registra,
  quadro a quadro, a posição desenhada do jogador remoto e dos inimigos. Teleporte = salto de mais de 1,2 m num quadro;
  travada = parado mais de 150 ms enquanto deveria andar. Também mede as paradas reais no anfitrião, para comparar.

Resultado de 28/11 (rede ruim: base 90 ms, variação 220 ms, travadas de 900 ms; 25 s):

| | antes | depois |
|---|---|---|
| teleportes do jogador remoto | 18 | 0 |
| teleportes dos inimigos | 19 | 0 |
| tráfego (sobe / desce) | 25 / 49 KB/s | 13 / 14 KB/s |

Precisa do harness de testes (`t3.html` gerado do `index.html`, servidor em 8766) e de um servidor MQTT local na 8899.
