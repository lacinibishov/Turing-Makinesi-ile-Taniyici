import string

class TuringMachine:
    def __init__(self, tape_input):
        self.tape = list(tape_input) + ['_'] 
        self.head = 0
        self.state = 'q0'
        self.transitions = self._build_transitions()

    def _build_transitions(self):
        transitions = {}
        digits = "0123456789"
        letters = string.ascii_uppercase

        for d in digits: transitions[('q0', d)] = ('q1', d, 'R')

        for d in digits: transitions[('q1', d)] = ('q2', d, 'R')

        for l in letters: transitions[('q2', l)] = ('q3', l, 'R')
 
        for l in letters: transitions[('q3', l)] = ('q4', l, 'R')

        for d in digits: transitions[('q4', d)] = ('q5', d, 'R')
 
        for d in digits: transitions[('q5', d)] = ('q6', d, 'R')

        for d in digits: transitions[('q6', d)] = ('q7', d, 'R')

        transitions[('q7', '_')] = ('q_kabul', '_', 'R')

        return transitions

    def run(self):
        print(f"\n--- Girdi İşleniyor: {''.join(self.tape[:-1])} ---")
        
        while self.state not in ['q_kabul', 'q_red']:
            if self.head >= len(self.tape):
                self.tape.append('_')
                
            read_symbol = self.tape[self.head]
            action = self.transitions.get((self.state, read_symbol))

            if action is None:
                print(f"Durum: {self.state:<4} | Okunan: '{read_symbol}' | Bant: {''.join(self.tape)}")
                print("HATA! Beklenmeyen karakter (küçük harf, yanlış tip) veya yanlış uzunluk.")
                self.state = 'q_red'
                break

            new_state, write_symbol, direction = action

            print(f"Durum: {self.state:<4} | Okunan: '{read_symbol}' | Kafa Hareketi: {direction} | Bant: {''.join(self.tape)}")

            self.tape[self.head] = write_symbol
            self.state = new_state

            if direction == 'R':
                self.head += 1
            elif direction == 'L':
                self.head -= 1

        print(f"Son Durum: {self.state}")
        if self.state == 'q_kabul':
            print("Sonuç: KABUL\n")
        else:
            print("Sonuç: RED\n")

if __name__ == "__main__":
    print("=== TURING MAKİNESİ PLAKA TANIYICI ===")
    print("Kabul Edilen Format: NNLLNNN (Örn: 55AB123)")
    print("Çıkmak için 'q' veya 'çıkış' yazabilirsiniz.\n")

    while True:

        kullanici_girdisi = input("Lütfen kontrol edilecek plakayı girin: ").strip()
 
        if kullanici_girdisi.lower() in ['q', 'çıkış', 'cikis', 'exit']:
            print("Program sonlandırılıyor. İyi çalışmalar!")
            break
            
        if not kullanici_girdisi:
            print("Giriş boş olamaz! Lütfen tekrar deneyin.\n")
            continue

        tm = TuringMachine(kullanici_girdisi)
        tm.run()