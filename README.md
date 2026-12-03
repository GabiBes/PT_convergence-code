# Konvergenz der Störungstheorie: Ein Stark Effekt Toy-Modell

## 1. Das Modellsystem
Um die Gültigkeit und Genauigkeit der Störungstheorie zu illustrieren, betrachten wir ein Zwei-Niveau-System. Dieses repräsentiert zwei atomare Zustände (z. B. $1s$ und $2s$) mit einer Energiedifferenz $\Delta E = E_2^{(0)} - E_1^{(0)}$. Unsere Störung $\hat{H}'$ (das externe elektrische Feld), koppelt (mischt) beide Zustände.

Der Gesamthamiltonian lautet (siehe Gl. (1.4)-(1.9) aus dem Skript, hier ist eine etwas abgekürzte Notation):

$$ \hat{H} = \hat{H}_0 + \lambda \hat{H}' = \begin{pmatrix} E_1^{(0)} & 0 \ 0 & E_2^{(0)} \end{pmatrix} + \begin{pmatrix} 0 & \lambda V \ \lambda V & 0 \end{pmatrix} $$

wobei $\lambda$ die dimensionslose Störungsstärke und $V$ das Kopplungsmatrixelement ist.

## 2. Exakte Lösung
Durch Diagonalisierung der $2\times2$-Matrix erhalten wir die exakte Energie des Grundzustands:

$$ E_{\text{exakt}} = \frac{E_1^{(0)} + E_2^{(0)}}{2} - \sqrt{\left(\frac{E_2^{(0)} - E_1^{(0)}}{2}\right)^2 + (\lambda V)^2} $$

### 2.1 Lösung aus der Störungstheorie

Unter Verwendung der nicht-entarteten Störungstheorie wird die Energie des Grundzustands wie folgt entwickelt:

$$ E_{\text{approx}} = E_1^{(0)} + \lambda \langle 1 | \hat{H}' | 1 \rangle + \lambda^2 \frac{|\langle 2 | \hat{H}' | 1 \rangle|^2}{E_1^{(0)} - E_2^{(0)}} + \dots $$

Für unser Modell ist die Korrektur erster Ordnung $\Delta E^{(1)}$ gleich Null (siehe Vorlesung), und die Korrektur zweiter Ordnung lautet:

$$ \Delta E^{(2)} = - \frac{(\lambda V)^2}{\Delta E} $$

Somit ergibt sich die Näherung $E_{\text{approx}} = E_1^{(0)} - \frac{(\lambda V)^2}{\Delta E}$.

## 3. Analyse der Konvergenz
Die Genauigkeit des perturbativen Ansatzes hängt vom Verhältnis zwischen der Störungsstärke $\lambda V$ und der Energieaufspaltung des ungestörten Systems ab. In der Abbildung setzen wir die Kopplungsstärke $V$ gleich der Energiedifferenz $\Delta E$ (d. h. $V = \Delta E$). In diesem Fall entspricht ein Störungsfaktor von $\lambda = 1.0$ einer Kopplungsstärke, die exakt der Energieaufspaltung entspricht.

![Vergleich zwischen der exakten Energielösung und der Störungstheorie zweiter Ordnung, zusammen mit der Analyse des relativen Fehlers.](PT_convergence.png)
*Abbildung 1: Vergleich zwischen der exakten Energielösung und der Störungstheorie zweiter Ordnung, zusammen mit der Analyse des relativen Fehlers.*

Wie in Abbildung 1 zu sehen ist, liefert die Störungstheorie für sehr kleine $\lambda$ eine exzellente Näherung, weicht jedoch schnell ab, wenn die Störung zunimmt. Insbesondere beobachten wir, dass:

*   eine relative Abweichung von **1%** bei $\lambda \approx 0,10$ (Kopplungsstärke ist 10% der Energieaufspaltung $\Delta E$) erreicht wird.
*   eine relative Abweichung von **10%** bei $\lambda \approx 0,31$ erreicht wird.

Diese Ergebnisse zeigen, dass die Störungstheorie nur dann als „hochpräzise“ (innerhalb von 1%) betrachtet werden kann, wenn die Störung deutlich kleiner ist als die Energieaufspaltung des Systems.
