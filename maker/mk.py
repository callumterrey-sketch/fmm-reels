import json
cta=lambda t,p:{"k":"end","t":t,"p":p,"b":"$39. Link in my bio."}
P=lambda **k:{"k":"prompt",**k}
D={
"receipt":[
 {"k":"receipt","z":104,"t":"You paid £240 for AI last year. *Here’s your receipt.*","h":"YOUR AI, 2026","s":"example customer copy","l":[["12 months at £20","£240.00"],"-",["Recipes","x94"],["Emails to your boss","x61"],["Settling arguments","x33"],["Business ideas","x0"],"-",["IT MADE YOU","£0.00","t"]]},
 {"k":"end","z":150,"t":"Same £20. *Better questions.*","p":"Five to ask it this year. Do them in order."},
 P(n="1",z=112,t="What have I already solved?",q="Ask me one question at a time about my life and my job. After ten, tell me three problems I’ve solved that other people still have."),
 P(n="2",z=112,t="Who’d pay for help with it?",q="Take the best one. Describe the person who has that problem right now, and where I’d find five of them this week."),
 P(n="3",z=112,t="What small thing could I sell?",q="Give me three small things I could make for that person in a week of evenings. Tell me the weak point of each."),
 P(n="4",z=112,t="Would they really buy it?",q="Write a short message asking five real people if they’d pay for this. Make it easy for them to say no."),
 P(n="5",z=112,t="What’s tonight’s job?",q="I’ve got one hour and I’m tired. Give me one job that moves this forward, and tell me when it’s done."),
 cta("Want it to *walk you through it?*","The AI Business Kit asks about your life, helps you plan the product and gives you one job a day.")],
"timesheet":[
 {"k":"board","z":94,"t":"You hired a genius for £20 a month. *Its timesheet:*","h":"YOUR AI’S WEEK","l":[["MON","Pasta recipe"],["TUE","Nothing","no"],["WED","Reworded an email"],["THU","Nothing","no"],["FRI","Named a cat"],["SAT","Nothing","no"],["SUN","Lost an argument"]],"f":"Worked 11 minutes."},
 {"k":"board","z":124,"t":"Put it on *the evening shift.*","h":"YOUR AI, TONIGHT","l":[["7:00","What have I solved?"],["7:15","Who’d pay for it?"],["7:30","What could I sell?"],["7:45","What do I charge?"],["8:00","Write the first post"],["8:15","Who do I ask first?"],["8:30","Tomorrow’s job","gd"]],"f":"One evening. *One plan.*"},
 P(n="7:00",z=104,t="Start with what you know",q="Interview me about my job. Find something I do without thinking that other people struggle with."),
 P(n="7:30",z=104,t="Make it small",q="Turn that into one thing I could finish in a week of evenings. If it needs longer, make it smaller."),
 P(n="7:45",z=104,t="Put a price on it",q="Show me what people charge for something similar, with links. Then suggest a starting price and say why."),
 P(n="8:15",z=104,t="Ask a real person",q="Who’s the first person I should show this to, and what do I say? Keep it to three sentences."),
 cta("Give it *a proper job.*","The AI Business Kit turns your answers into a plan, the posts and one job a day.")],
"subscriptions":[
 {"k":"phone","z":118,"t":"If your subscriptions *could talk:*","n":[["Who is this?","","Gym, £28 a month","G","#2d5f86"],["Same again?","","Takeaway","T","#8a5a1c"],["You haven’t opened me since spring.","","Language app","L","#57418c"],["Can we talk?","g","Your AI, £20 a month"]]},
 {"k":"text","n":["Four hours last night. Proud of you.","","Films, £11 a month","F","#8f2f2a"]},
 {"k":"text","n":["Who is this?","","Gym, £28 a month","G","#2d5f86"]},
 {"k":"text","n":["You haven’t opened me since spring.","","Language app","L","#57418c"]},
 {"k":"text","n":["I can plan a whole business. You asked about pasta.","g","Your AI, £20 a month"]},
 P(z=104,t="Only one of them can *build with you.*",q="I pay for you every month. Ask me questions until you find one way I could use you to make something people would pay for."),
 {"k":"end","z":124,"t":"Give it *one evening.*","p":"If you want the steps after that, they’re in the AI Business Kit.","b":"$39. Link in my bio."}],
"excuses":[
 {"k":"receipt","z":120,"t":"Your 2026 excuses. *Itemised.*","h":"EXCUSES, 2026","s":"example customer copy","l":[["Too tired","x141"],["No ideas","x88"],["Nobody would buy it","x40"],["No time","x37"],["After Christmas","x1"],"-",["VALID UNTIL","TODAY","t"]]},
 P(x=["Too tired","x141"],z=112,t="Then make the job smaller.",q="I’ve just finished work and I’m knackered. Give me a job I can do in 15 minutes from the sofa."),
 P(x=["No ideas","x88"],z=112,t="You’ve got them. Let it dig.",q="Ask me what people come to me for help with. Keep going until you find something they’d pay for."),
 P(x=["Nobody would buy it","x40"],z=112,t="You haven’t asked yet.",q="Give me five kinds of people to ask, and one honest question that tells me if they’d pay."),
 P(x=["No time","x37"],z=112,t="Find the one hour.",q="Ask me about my normal week. Then find three separate hours I could use without giving up sleep or family."),
 P(x=["After Christmas","x1"],z=112,t="It’s after Christmas.",q="Plan my first seven evenings. One small job each. Start tonight."),
 cta("Which one was *yours?*","Tell me in the comments. When you’re ready to start, the steps are in the AI Business Kit.")],
"sofa":[
 {"k":"board","z":104,"t":"Where your evening *really goes:*","h":"TUESDAY","l":[["6:00","Home"],["6:20","Sofa"],["6:30","Phone"],["7:30","Dinner"],["8:00","Phone again","no"],["9:00","One more episode"],["11:00","“I’ll start tomorrow”","no"]],"f":"Built today: *nothing.*"},
 {"k":"board","z":124,"t":"Keep the sofa. *Take one hour.*","h":"TUESDAY, BETTER","l":[["6:00","Home"],["6:20","Sofa"],["6:30","Phone"],["7:30","Dinner"],["8:00","One hour with AI","gd"],["9:00","One more episode"],["11:00","Bed. You started"]],"f":"Same evening. *One hour changed.*"},
 P(n="8:00",z=104,t="First 20 minutes: talk",q="Ask me ten quick questions about what I’m good at and what annoys people I know. One at a time."),
 P(n="8:20",z=104,t="Next 20: choose",q="Pick the one idea I could finish soonest. Tell me who it’s for and what could go wrong."),
 P(n="8:40",z=104,t="Last 20: do one thing",q="Write the message I’ll send one person tonight to ask if they’d want this. Then tell me to stop."),
 cta("Then watch *your episode.*","The AI Business Kit gives you one job a night, so you never sit down wondering where to start.")]}
json.dump(D,open('car/decks.json','w'),ensure_ascii=False,indent=1)
