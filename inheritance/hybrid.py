class Grandparents():
      def home(self):
            print("sweet home")
class parent1boy(Grandparents):
      def bike(self):
            print("bike yeduthuko")            
      def car(self):
            print("car yeduthuko")
      def land(self):
            print(" landord uh nga sir") 
class parent2girl(Grandparents):
      def sothu(self):
            print("parents sothu yengalku")     
      def rich(self):
             print("bros help sis grow")
class child1parent1(parent1boy):
              def college(self):
                     print("college fee katanum")
              def  study(self):
                     print("padikirom valaruom")
              def advise(self):
                     print("life gets urrupadi after many serupadi") 
class child2parent1(parent1boy,parent2girl):
              def dress(self):
                     print("bro lemme wear your dress")
              def  hangout(self):
                     print("ooru suthurom")
              def athaponnu(self):
                     print("veetuku ponnu ketu vanthurukom") 
class child1parent2(parent2girl):
              def school(self):
                     print("full of hw")
              def  exam(self):
                     print("intha exam aachu pass pannanum")
              def sport(self):
                     print("title win panrom da mapla") 
class child2parent2(parent2girl):
              def mamapaiyan(self):
                     print("avan yen chelam da avan yen chelam da")
              def  gossip(self):
                     print("ava yennn sonna nu theriyumma ")
              def expense(self):
                     print("messho wishlist la irukurathu illamae vaangunum")                    
                                                           
chi=child1parent1()
chi.home()             
