public class E22 {                                      // the program
    public static void main(String[] args) {            // start
        int[] ratings = { 4, 9, 1 };                    // customer reviews
        for (int n : ratings) {                         // each one
            try {                                       // one try per rating
                check(n);                               // can throw
                System.out.println(n + ": accepted");   // only if there is no error
            } catch (InvalidRatingException e) {        // my error
                System.out.println(e.getMessage());     // my message
            }                                           // end of catch
        }                                               // end of for
    }                                                   // end of main

    static void check(int rating) throws InvalidRatingException {  // I warn
        if (rating < 1 || rating > 5) {                 // outside the stars
            throw new InvalidRatingException(rating);   // I throw
        }                                               // end of if
    }                                                   // end of check
}                                                       // end of class E22

class InvalidRatingException extends Exception {        // checked: we must handle it
    InvalidRatingException(int rating) {                // constructor
        super(rating + ": a rating goes from 1 to 5");  // the message
    }                                                   // end of InvalidRatingException
}                                                       // end of class
