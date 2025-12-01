class Message:
    def __init__(self, sender, receiver, timestamp, id_msg):
        self.sender = sender
        self.receiver = receiver
        self.timestamp = timestamp
        self.id_msg = id_msg

    def __repr__(self):
        return f"Mensagem(id={self.id_msg}, de={self.sender}, para={self.receiver}, ts={self.timestamp})"


class Process:
    def __init__(self, name):
        self.name = name
        self.clock = 0
        self.log = []

    def tick(self):
        """Aplica a Regra 1: incrementa o relógio lógico antes de qualquer evento."""
        self.clock += 1

    def internal_event(self):
        self.tick()
        self.log.append(f"{self.name}: evento interno -> timestamp {self.clock}")
        print(self.log[-1])

    def send_message(self, receiver, msg_id):
        """Envia mensagem com timestamp atual."""
        self.tick()
        msg = Message(self.name, receiver.name, self.clock, msg_id)
        self.log.append(f"{self.name} envia {msg_id} → {receiver.name} com ts={self.clock}")
        print(self.log[-1])
        return msg

    def receive_message(self, msg: Message):
        """Recebe mensagem aplicando a Regra 2."""
        old_clock = self.clock
        self.clock = max(self.clock, msg.timestamp)
        self.tick()
        self.log.append(
            f"{self.name}: recebe {msg.id_msg} de {msg.sender} (ts recebido={msg.timestamp}) "
            f"clock antes={old_clock} → depois={self.clock}"
        )
        print(self.log[-1])


# -----------------------------
#   SIMULAÇÃO DOS EVENTOS
# -----------------------------

def main():
    print("\n=== INÍCIO DA SIMULAÇÃO ===\n")

    # Criando os processos
    P1 = Process("P1")
    P2 = Process("P2")
    P3 = Process("P3")

    # Sequência de eventos da atividade
    P1.internal_event()                          # 1
    m1 = P2.send_message(P3, "m1")               # 2
    P3.receive_message(m1)                       # 3
    m2 = P1.send_message(P2, "m2")               # 4
    P3.internal_event()                          # 5
    P2.receive_message(m2)                       # 6
    m3 = P2.send_message(P1, "m3")               # 7
    P1.receive_message(m3)                       # 8

    print("\n=== FIM DA SIMULAÇÃO ===\n")

    # Logs finais
    for p in [P1, P2, P3]:
        print(f"\nLog de {p.name} (clock final = {p.clock}):")
        for entry in p.log:
            print("  -", entry)


if __name__ == "__main__":
    main()
