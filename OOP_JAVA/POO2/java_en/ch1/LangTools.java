// no import: java.lang is always there
public class LangTools {
    public static void main(String[] args) {              // start
        String question = "Where is my parcel?";          // the class String
        // length, capital letters
        System.out.println(question.length() + " " + question.toUpperCase());
        System.out.println(question.contains("parcel"));  // is the word inside?
        System.out.println(question.split(" ").length + " parts");  // cuts at the spaces
        int price = Integer.parseInt("2500");             // text -> integer
        System.out.println(Math.max(price, 3000) + " " + Math.round(2.6));  // the class Math
        StringBuilder context = new StringBuilder();      // a text we can change
        for (int i = 1; i <= 3; i++) {                    // three messages
            context.append("message").append(i).append(" ");  // adds at the end
        }                                                 // end of for
        System.out.println(context);                      // shows the final text
    }                                                     // end of main
}                                                         // end of class LangTools
