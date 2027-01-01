from narrate import narrate
narrate('chain',speed=1.08,tail=2.0,L=[
("He paid back a thousand dollars. He still owes a thousand dollars.",["He *paid back*","#a thousand# dollars.","He *still owes*","a *thousand* dollars."],.4),
("It started with a new phone, on a credit card.",["It started with","a *new phone,*","on a *credit card.*"],.3),
("The payment was only twenty dollars a month. Easy.",["The payment was","only #twenty dollars#","a month.","*Easy.*"],.35),
("But the card charged two percent a month. That's twenty dollars.",["But the card charged","*two percent* a month.","That's *twenty dollars.*"],.3),
("Every payment fed the interest. The debt never moved.",["Every payment","fed the *interest.*","The *debt*","*never moved.*"],.35),
("Fifty months. A thousand dollars, gone.",["*Fifty* months.","A *thousand* dollars,","*gone.*"],.3),
("The phone was already dead. The debt was not.",["The phone was","already *dead.*","The *debt* was not."],.5),
("Then he did one small thing. He added one dollar a day.",["Then he did","one *small thing.*","He added","#one dollar# a day."],.35),
("Twenty feeds the interest. The other thirty hits the debt.",["*Twenty* feeds","the interest.","The #other thirty#","*hits* the debt."],.3),
("Next month, the interest is smaller, so the next hit is bigger.",["Next month,","the interest is *smaller,*","so the next hit","is #bigger.#"],.35),
("Fifty months got him nowhere. Twenty-six months broke the chain.",["*Fifty* months","got him *nowhere.*","#Twenty-six# months","*broke the chain.*"],.5),
("Interest keeps you paying. Extra sets you free.",["Interest keeps","you *paying.*","*Extra* sets","you #free.#"],.45),
("So, which debt would you break first?",["So, *which debt*","would *you*","#break first?#"],2)])
