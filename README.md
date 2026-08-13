## 🗺️ Roadmap de Evolución del Proyecto

- [x] **Fase 1: Alta Disponibilidad & Autosanación Base (Completado)**
  - [x] Despliegue declarativo de microservicios con 3 réplicas mediante `deployment.yaml`.
  - [x] Simulación de falla crítica mediante la eliminación manual de pods.
  - [x] Verificación de la capacidad de autosanación (*Self-healing*) del plano de control de Kubernetes.
  - [x] Inspección de logs en tiempo real para validación de salud operativa.

- [ ] **Fase 2: Estrategias de Tolerancia a Fallas Avanzadas**
  - [ ] Implementación de `PodDisruptionBudgets` (PDB) para garantizar quórum durante mantenimientos.
  - [ ] Configuración de Reglas de Anti-Afinidad (*Pod Anti-Affinity*) para evitar concentrar réplicas en un mismo nodo.
  - [ ] Integración de *Liveness* y *Readiness Probes* con HTTP Healthchecks.

- [ ] **Fase 3: Observabilidad y Resiliencia Automatizada**
  - [ ] Alertas automáticas de reinicios inesperados (*CrashLoopBackOff*) vía Alertmanager.
  - [ ] Pruebas de Chaos Engineering utilizando Chaos Mesh o LitmusChaos.

---

## 📊 Roadmap Gráfico

```mermaid
flowchart TD
    subgraph F1["Fase 1: Self-Healing Base (Completado)"]
        A1["kubectl apply deployment.yaml"]
        A2["Simulación de Falla (delete pod)"]
        A3["Recreación Automática de Pods"]
    end

    subgraph F2["Fase 2: Tolerancia Avanzada"]
        B1["PodDisruptionBudgets (PDB)"]
        B2["Pod Anti-Affinity Rules"]
        B3["Liveness & Readiness Probes"]
    end

    subgraph F3["Fase 3: Chaos & Observabilidad"]
        C1["Pruebas de Chaos Engineering"]
        C2["Alertas Alertmanager (Restarts)"]
        C3["Zero-Downtime Resilience"]
    end

    F1 --> F2 --> F3
