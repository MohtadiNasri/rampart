# Deliberately insecure image for Rampart's container-k8s-hardening skill. Do not use.
FROM maven:latest
WORKDIR /app
COPY . .
ARG DB_PASSWORD=SuperSecret123
ENV DB_PASSWORD=$DB_PASSWORD
RUN mvn -B package
EXPOSE 8080 22
CMD ["java", "-jar", "target/animal-api.jar"]
