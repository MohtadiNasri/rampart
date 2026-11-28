# Feature brief: veterinarian portal (demo input for threat-modeling)

We want external veterinarians to log in and upload vaccination certificates (PDF) for animals they treat.

- Vets sign in with email + password on a new public web app (React) hosted on our cluster.
- The app calls the existing internal Animal API (Quarkus) through the API gateway.
- Uploaded PDFs go to an S3 bucket; a worker extracts dates with an OCR library and writes them to PostgreSQL.
- Farm owners get an email notification with a link to the certificate.
- Admins at our company can approve or revoke vet accounts.
- Launch target: 6 weeks. 2,000 vets, 40,000 farms.
