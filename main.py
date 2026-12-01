import random
import tkinter as tk
from tkinter import ttk

# Basic kana, dakuten/handakuten, and contracted (youon) combinations.
HIRAGANA = {
    'a':'あ','i':'い','u':'う','e':'え','o':'お',
    'ka':'か','ki':'き','ku':'く','ke':'け','ko':'こ',
    'sa':'さ','shi':'し','su':'す','se':'せ','so':'そ',
    'ta':'た','chi':'ち','tsu':'つ','te':'て','to':'と',
    'na':'な','ni':'に','nu':'ぬ','ne':'ね','no':'の',
    'ha':'は','hi':'ひ','fu':'ふ','he':'へ','ho':'ほ',
    'ma':'ま','mi':'み','mu':'む','me':'め','mo':'も',
    'ya':'や','yu':'ゆ','yo':'よ',
    'ra':'ら','ri':'り','ru':'る','re':'れ','ro':'ろ',
    'wa':'わ','wo':'を','n':'ん',
    'ga':'が','gi':'ぎ','gu':'ぐ','ge':'げ','go':'ご',
    'za':'ざ','ji':'じ','zu':'ず','ze':'ぜ','zo':'ぞ',
    'da':'だ','di':'ぢ','du':'づ','de':'で','do':'ど',
    'ba':'ば','bi':'び','bu':'ぶ','be':'べ','bo':'ぼ',
    'pa':'ぱ','pi':'ぴ','pu':'ぷ','pe':'ぺ','po':'ぽ',
    'kya':'きゃ','kyu':'きゅ','kyo':'きょ',
    'sha':'しゃ','shu':'しゅ','sho':'しょ',
    'cha':'ちゃ','chu':'ちゅ','cho':'ちょ',
    'nya':'にゃ','nyu':'にゅ','nyo':'にょ',
    'hya':'ひゃ','hyu':'ひゅ','hyo':'ひょ',
    'mya':'みゃ','myu':'みゅ','myo':'みょ',
    'rya':'りゃ','ryu':'りゅ','ryo':'りょ',
    'gya':'ぎゃ','gyu':'ぎゅ','gyo':'ぎょ',
    'ja':'じゃ','ju':'じゅ','jo':'じょ',
    'dya':'ぢゃ','dyu':'ぢゅ','dyo':'ぢょ',
    'bya':'びゃ','byu':'びゅ','byo':'びょ',
    'pya':'ぴゃ','pyu':'ぴゅ','pyo':'ぴょ',
}

# Practice groups, in the same order as the dictionary above.
BASIC_KEYS = list(HIRAGANA)[:46]
DAKUTEN_KEYS = list(HIRAGANA)[46:71]
CONTRACTED_KEYS = list(HIRAGANA)[71:]

# Alternate accepted spellings for the same sound.
ALIASES = {
    'shi': {'si'}, 'chi': {'ti'}, 'tsu': {'tu'}, 'fu': {'hu'},
    'ji': {'zi'}, 'di': {'ji', 'zi'}, 'du': {'zu'},
    'sha': {'sya'}, 'shu': {'syu'}, 'sho': {'syo'},
    'cha': {'tya', 'cya'}, 'chu': {'tyu', 'cyu'}, 'cho': {'tyo', 'cyo'},
    'ja': {'jya', 'zya'}, 'ju': {'jyu', 'zyu'}, 'jo': {'jyo', 'zyo'},
    'dya': {'ja', 'jya'}, 'dyu': {'ju', 'jyu'}, 'dyo': {'jo', 'jyo'},
    'wo': {'o'},
}

# Katakana equivalents of the full hiragana practice set.
KATAKANA = {romaji: ''.join(chr(ord(c) + 0x60) for c in kana)
            for romaji, kana in HIRAGANA.items()}

BG = '#f6f7fb'
DARK = '#20283a'
MUTED = '#64748b'
BLUE = '#4066db'
GREEN = '#d9f6e5'
RED = '#ffe0e0'

class HiraganaPractice:
    def __init__(self, root):
        self.root = root
        root.title('Japanese Kana Practice')
        root.geometry('560x600')
        root.minsize(470, 540)
        root.configure(bg=BG)
        self.after_id = None
        self.frame = tk.Frame(root, bg=BG, padx=30, pady=24)
        self.frame.pack(fill='both', expand=True)
        self.show_menu()

    def clear_screen(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        for widget in self.frame.winfo_children():
            widget.destroy()

    def show_menu(self):
        self.clear_screen()
        tk.Label(self.frame, text='Kana Practice', font=('Arial', 27, 'bold'),
                 bg=BG, fg=DARK).pack(pady=(45, 10))
        tk.Label(self.frame, text='What would you like to practice?',
                 font=('Arial', 14), bg=BG, fg=MUTED).pack(pady=(0, 40))
        for title, subtitle, mode in [
            ('ひらがな  Hiragana', '107 characters and combinations', 'hiragana'),
            ('カタカナ  Katakana', '107 characters and combinations', 'katakana'),
            ('Both  •  Mixed', 'Hiragana and katakana together', 'both'),
        ]:
            block = tk.Frame(self.frame, bg=BG)
            block.pack(fill='x', pady=8)
            tk.Button(block, text=title, font=('Arial', 17, 'bold'), bg='white',
                      fg=DARK, activebackground='#e8edff', relief='flat', bd=0,
                      cursor='hand2', command=lambda m=mode: self.show_categories(m)
                      ).pack(fill='x', ipady=15)
            tk.Label(block, text=subtitle, font=('Arial', 10),
                     bg=BG, fg=MUTED).pack(pady=(5, 0))

    def show_categories(self, practice_mode):
        self.practice_mode = practice_mode
        self.clear_screen()
        tk.Button(self.frame, text='← Back', font=('Arial', 11), bg=BG,
                  fg=BLUE, relief='flat', cursor='hand2',
                  command=self.show_menu).pack(anchor='w')
        tk.Label(self.frame, text='Choose what to practice',
                 font=('Arial', 23, 'bold'), bg=BG, fg=DARK).pack(pady=(50, 12))
        tk.Label(self.frame, text='Select one or more groups.',
                 font=('Arial', 13), bg=BG, fg=MUTED).pack(pady=(0, 30))

        self.category_vars = {
            'basic': tk.BooleanVar(value=True),
            'dakuten': tk.BooleanVar(value=False),
            'contracted': tk.BooleanVar(value=False),
        }
        categories = [
            ('basic', 'Basics', 'あ  か  さ  •  46 characters'),
            ('dakuten', 'Dakuten / Handakuten', 'が  ざ  ぱ  •  25 characters'),
            ('contracted', 'Contracted sounds', 'きゃ  しゅ  ちょ  •  36 combinations'),
        ]
        for key, title, subtitle in categories:
            block = tk.Frame(self.frame, bg='white', padx=15, pady=10)
            block.pack(fill='x', pady=7)
            tk.Checkbutton(block, text=title, variable=self.category_vars[key],
                           font=('Arial', 15, 'bold'), bg='white', fg=DARK,
                           activebackground='white', selectcolor='white',
                           cursor='hand2', anchor='w').pack(fill='x')
            tk.Label(block, text=subtitle, font=('Arial', 11),
                     bg='white', fg=MUTED, anchor='w').pack(fill='x', padx=(25, 0))

        self.selection_error = tk.Label(self.frame, text='',
                                        font=('Arial', 11), bg=BG, fg='#bd3030')
        self.selection_error.pack(pady=(12, 0))
        tk.Button(self.frame, text='Start Practice', font=('Arial', 16, 'bold'),
                  bg=BLUE, fg='white', activebackground='#2e4db0',
                  activeforeground='white', relief='flat', cursor='hand2',
                  command=self.start_selected).pack(fill='x', pady=(12, 0), ipady=13)

    def start_selected(self):
        groups = {
            'basic': BASIC_KEYS,
            'dakuten': DAKUTEN_KEYS,
            'contracted': CONTRACTED_KEYS,
        }
        self.active_keys = [key for group, keys in groups.items()
                            if self.category_vars[group].get() for key in keys]
        if not self.active_keys:
            self.selection_error.config(text='Select at least one group to continue.')
            return
        self.start(self.practice_mode)

    def start(self, practice_mode):
        self.practice_mode = practice_mode
        self.score = 0
        self.total = 0
        self.mistakes = {(script, key): 0
                         for script in ('hiragana', 'katakana')
                         for key in HIRAGANA}
        self.clear_screen()
        top = tk.Frame(self.frame, bg=BG)
        top.pack(fill='x')
        tk.Button(top, text='← Back to Menu', font=('Arial', 10),
                  bg=BG, fg=BLUE, relief='flat', cursor='hand2',
                  command=lambda: self.show_categories(self.practice_mode)).pack(side='left')
        titles = {'hiragana': 'ひらがな Practice',
                  'katakana': 'カタカナ Practice',
                  'both': 'Kana Mixed Practice'}
        self.header = tk.Label(self.frame, text=titles[practice_mode],
                               font=('Arial', 23, 'bold'), bg=BG, fg=DARK)
        self.header.pack(pady=(18, 10))
        self.stats = tk.Label(self.frame, text='', font=('Arial', 12), bg=BG, fg=MUTED)
        self.stats.pack()
        self.mode_label = tk.Label(self.frame, font=('Arial', 12, 'bold'), bg=BG, fg=BLUE)
        self.mode_label.pack(pady=(30, 10))
        self.prompt = tk.Label(self.frame, font=('Arial', 45, 'bold'), bg=BG, fg=DARK)
        self.prompt.pack(pady=(0, 24))
        self.answer_area = tk.Frame(self.frame, bg=BG)
        self.answer_area.pack(fill='x')
        self.feedback = tk.Label(self.frame, text='', font=('Arial', 13, 'bold'), bg=BG, fg=DARK)
        self.feedback.pack(pady=(22, 0))
        tk.Label(self.frame, text='Press Enter to submit typed answers',
                 font=('Arial', 10), bg=BG, fg=MUTED).pack(side='bottom', pady=(15, 0))
        self.next_question()

    def update_stats(self):
        accuracy = round(100 * self.score / self.total) if self.total else 0
        self.stats.config(text=f'Correct: {self.score}/{self.total}     •     Accuracy: {accuracy}%')

    def next_question(self):
        self.after_id = None
        self.answered = False
        self.feedback.config(text='', fg=DARK)
        for widget in self.answer_area.winfo_children():
            widget.destroy()
        scripts = (('hiragana', 'katakana') if self.practice_mode == 'both'
                   else (self.practice_mode,))
        # Pick the script first, giving each script equal exposure in mixed mode.
        self.script = random.choice(scripts)
        self.kana_map = HIRAGANA if self.script == 'hiragana' else KATAKANA
        keys = self.active_keys
        weights = [1 + self.mistakes[(self.script, key)] * 2 for key in keys]
        self.romaji = random.choices(keys, weights=weights, k=1)[0]
        self.kana = self.kana_map[self.romaji]
        self.mode = random.choice(['choice', 'typing'])
        self.update_stats()
        script_name = self.script.upper()
        if self.mode == 'choice':
            self.mode_label.config(text=f'CHOOSE THE {script_name}')
            self.prompt.config(text=self.romaji)
            others = random.sample([self.kana_map[k] for k in self.active_keys if k != self.romaji], 3)
            options = others + [self.kana]
            random.shuffle(options)
            self.buttons = []
            for i, option in enumerate(options):
                button = tk.Button(self.answer_area, text=option, font=('Arial', 32),
                                   bg='white', fg=DARK, activebackground='#e8edff',
                                   relief='flat', bd=0, cursor='hand2',
                                   command=lambda v=option: self.check(v))
                button.grid(row=i//2, column=i%2, sticky='nsew', padx=7, pady=7, ipady=12)
                self.buttons.append(button)
            self.answer_area.columnconfigure(0, weight=1)
            self.answer_area.columnconfigure(1, weight=1)
        else:
            self.mode_label.config(text=f'TYPE THE ROMAJI  •  {script_name}')
            self.prompt.config(text=self.kana)
            self.entry = tk.Entry(self.answer_area, font=('Arial', 22),
                                  justify='center', relief='solid', bd=1)
            self.entry.pack(fill='x', padx=55, ipady=10)
            self.entry.bind('<Return>', lambda event: self.check(self.entry.get()))
            self.entry.focus_set()
            tk.Button(self.answer_area, text='Check answer', font=('Arial', 13, 'bold'),
                      bg=BLUE, fg='white', activebackground='#2e4db0',
                      activeforeground='white', relief='flat', cursor='hand2',
                      command=lambda: self.check(self.entry.get())
                      ).pack(pady=16, ipadx=25, ipady=9)

    def check(self, answer):
        if self.answered:
            return
        if self.mode == 'typing' and not answer.strip():
            return
        self.answered = True
        correct = (answer == self.kana if self.mode == 'choice'
                   else answer.strip().lower() in
                   ({self.romaji} | ALIASES.get(self.romaji, set())))
        self.total += 1
        key = (self.script, self.romaji)
        if correct:
            self.score += 1
            self.mistakes[key] = max(0, self.mistakes[key] - 1)
            self.feedback.config(text='✓ Correct!', fg='#16824b')
        else:
            self.mistakes[key] += 1
            self.feedback.config(text=f'✗ {self.kana} = {self.romaji}', fg='#bd3030')
        if self.mode == 'choice':
            for button in self.buttons:
                if button['text'] == self.kana:
                    button.config(bg=GREEN)
                elif button['text'] == answer and not correct:
                    button.config(bg=RED)
                button.config(state='disabled', disabledforeground=DARK)
        else:
            self.entry.config(state='disabled')
        self.update_stats()
        self.after_id = self.root.after(1100, self.next_question)

if __name__ == '__main__':
    root = tk.Tk()
    HiraganaPractice(root)
    root.mainloop()
