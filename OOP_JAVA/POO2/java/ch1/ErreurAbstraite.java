//! nocompile
public class ErreurAbstraite {                  // le programme
    public static void main(String[] args) {    // départ
        Agent a = new Agent();                  // interdit : la classe est abstraite
    }                                           // fin de main
}                                               // fin de la classe ErreurAbstraite

abstract class Agent {                          // une classe incomplète
    abstract String repondre(String question);  // la case vide
}                                               // fin de la classe Agent
