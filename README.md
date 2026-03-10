# 🛡️ Infraestructura Resiliente (K8s)

🚀 Paso 1: Clonar el entorno
Lo primero es bajar los manifiestos a su entorno local o instancia de nube (como Killercoda):

```bash
git clone [https://github.com/dbraca11/Infraestructura-Resiliente-K8s-.git](https://github.com/dbraca11/Infraestructura-Resiliente-K8s-.git)
cd Infraestructura-Resiliente-K8s-

🏗️ Paso 2: Despliegue de la Infraestructura (IaC)
Gracias al enfoque declarativo de Kubernetes, desplegamos el microservicio con 3 réplicas iniciales para garantizar que, ante la caída de una instancia, el servicio siga operando:

Bash
kubectl apply -f deployment.yaml

🔍 Paso 3: Verificación de Disponibilidad
Comprobamos que las réplicas estén correctamente orquestadas y distribuidas en el clúster:

Bash
kubectl get pods
⚡ Paso 4: Simulación de Fallo Crítico (Lo que verán en pantalla)
Para demostrar la resiliencia, simularemos la caída de un nodo o proceso eliminando un pod de forma manual. ¿Qué sucede durante la emulación?

Detección Inmediata: Kubernetes nota que el estado real (2 pods) no coincide con el estado deseado (3 pods).

Autosanación (Self-Healing): El clúster lanza instantáneamente una nueva instancia para reemplazar la fallida.

Continuidad: El tráfico nunca se interrumpe gracias al balanceo de carga interno.

Bash
# Ejecute esto mientras observa los pods para ver la magia:
kubectl delete pod [NOMBRE-DE-UN-POD]
🛠️ Paso 5: Verificación de Salud (Observabilidad)
Para demostrar que la nueva instancia está lista para procesar tráfico, revisamos los logs internos del pod recién creado:

Bash
kubectl logs [nombre-del-nuevo-pod]
🏁 Conclusión
Este flujo demuestra cómo la infraestructura moderna se gestiona a sí misma. No necesitamos un operador reiniciando servidores; Kubernetes garantiza que tu aplicación bancaria siempre esté en línea, sin importar los fallos de hardware o software.



Desarrollado por Darwin Braca IT Monitoring Specialist | DevOps & Cloud Architecture Enthusiast
