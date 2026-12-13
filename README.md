# robot-clock-segment-witness

## Français

Séparer les ruptures d’horloge des ruptures de cadence.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m robot_clock_segment_witness examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Séparer les ruptures d’horloge des ruptures de cadence

### Limites

Analyse de données fournies localement. Les résultats dépendent des hypothèses indiquées.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Separate clock resets from frame cadence gaps.

Synthetic data; no network access or secret required.

```sh
python -m robot_clock_segment_witness examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Separate clock resets from frame cadence gaps

### Limits

Analysis of supplied local data. Results depend on the stated assumptions.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Separar reinicios del reloj de saltos de cadencia.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m robot_clock_segment_witness examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Separar reinicios del reloj de saltos de cadencia

### Límites

Análisis de datos locales proporcionados. Los resultados dependen de las hipótesis indicadas.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.ros.org/en/rolling/p/rosbag2/
