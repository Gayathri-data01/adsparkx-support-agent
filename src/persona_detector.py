class PersonaDetector:
    def detect(self, message):
        msg = message.lower()

        technical_keywords = [
            "api", "logs", "authentication", "config",
            "server", "token", "debug", "error"
        ]

        frustrated_keywords = [
            "not working", "frustrated", "angry",
            "urgent", "hacked", "wrong",
            "nothing works", "help", "issue"
        ]

        business_keywords = [
            "impact", "operations", "revenue",
            "business", "clients", "loss", "deadline"
        ]

        for word in technical_keywords:
            if word in msg:
                return "Technical Expert"

        for word in frustrated_keywords:
            if word in msg:
                return "Frustrated User"

        for word in business_keywords:
            if word in msg:
                return "Business Executive"

        return "General User"