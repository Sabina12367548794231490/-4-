# Архитектура
```mermaid
flowchart TD
  U[Покупатель] --> B[bot]
  B --> C[catalog] & K[cart] & S[users] & O[orders]
  C & K & S & O --> D[storage]
```
