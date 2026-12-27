public class SeveralInterfaces {                          // the program
    public static void main(String[] args) {              // start
        VoiceAssistant a = new VoiceAssistant("Voice");   // one object
        a.listen("Where is my parcel?");                  // skill 1
        a.speak("It arrives tomorrow.");                  // skill 2
        // the same object, seen only as "can speak"
        CanSpeak p = a;
        p.speak("Anything else?");                        // allowed
        System.out.println(a instanceof CanListen);       // did it sign this contract?
    }                                                     // end of main
}                                                         // end of class

interface CanListen {                                     // first contract
    void listen(String sentence);                         // only one promise
}                                                         // end of interface CanListen

interface CanSpeak {                                      // second contract
    void speak(String sentence);                          // only one promise
}                                                         // end of interface CanSpeak

class Assistant {                                         // the parent class
    protected final String name;                          // the children can see it

    Assistant(String name) {                              // constructor
        this.name = name;                                 // fills the name
    }                                                     // end of Assistant
}                                                         // end of class Assistant

// 1 parent, 2 contracts
class VoiceAssistant extends Assistant implements CanListen, CanSpeak {
    VoiceAssistant(String name) {                         // constructor
        super(name);                                      // gives the name to the parent
    }                                                     // end of VoiceAssistant

    @Override                                             // I replace the inherited method
    public void listen(String sentence) {                 // promise of contract 1
        System.out.println(name + " hears: " + sentence);  // name comes from the parent
    }                                                     // end of listen

    @Override                                             // I replace the inherited method
    public void speak(String sentence) {                  // promise of contract 2
        System.out.println(name + " says: " + sentence);  // shows the answer
    }                                                     // end of speak
}                                                         // end of class VoiceAssistant
