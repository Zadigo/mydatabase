## Archictecture

```mermaid
flowchart LR
    F[(File)] <--> L(Live Diffusion Api) --> R((Redis Pub/Sub))
    R <--> |websocket|C1(Client n°1)
    R <--> |websocket|C2(Client n°2)
```
