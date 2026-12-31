from narrate import narrate
narrate('penny',speed=.97,tail=2.0,L=[
("One million dollars, today.",["#One million# dollars,","*today.*"],.25),
("Or one penny that doubles every day, for thirty days.",["Or *one penny*","that *doubles*","every day,","for *thirty* days."],.35),
("Most people take the million.",["*Most people*","take the #million.#"],.4),
("Day five. Sixteen cents.",["Day *five.*","*Sixteen* cents."],.25),
("Day ten. Five dollars.",["Day *ten.*","*Five* dollars."],.25),
("Day twenty. Five thousand.",["Day *twenty.*","*Five thousand.*"],.3),
("This is where almost everyone quits.",["This is where","almost everyone *quits.*"],.55),
("But on day twenty-eight, the penny passes the million.",["But on day","*twenty-eight,*","the penny *passes*","the #million.#"],.3),
("And on day thirty, it's worth more than five million.",["And on day *thirty,*","it's worth more than","#five million.#"],.6),
("Now, real money doesn't double every day.",["Now, *real* money","*doesn't* double","every day."],.25),
("But skills, savings, and businesses grow the same way.",["But *skills,*","*savings,*","and *businesses*","grow the *same* way."],.3),
("Slowly. And then, all at once.",["*Slowly.*","And then,","#all at once.#"],.5),
("So don't quit on day twenty.",["So *don't quit*","on day *twenty.*"],2)])
