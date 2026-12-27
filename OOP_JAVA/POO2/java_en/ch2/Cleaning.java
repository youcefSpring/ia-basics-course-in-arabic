public class Cleaning {                             // clean a data column
    public static void main(String[] args) {        // start
        // the stars given by the customers
        String[] review = { "4", "NA", "5", "", "12", "3" };
        int sum = 0;                                // total of the valid ratings
        int valid = 0;                              // how many valid ratings
        int missing = 0;                            // how many empty boxes
        int wrong = 0;                              // how many impossible ratings
        for (String a : review) {                   // each box
            try {                                   // one net per box
                sum = sum + read(a);                // can break in two ways
                valid++;                            // only if all is well
            } catch (NumberFormatException e) {     // NA or empty
                missing++;                          // a missing value
            } catch (IllegalArgumentException e) {  // 12 stars
                wrong++;                            // an impossible value
            }                                       // end of catch
        }                                           // end of for
        // the summary
        System.out.println(valid + " valid, " + missing + " missing");  // the summary
        System.out.println(wrong + " impossible");  // rest of the summary
        System.out.println("Average: " + (double) sum / valid);  // on the valid ones only
    }                                               // end of main

    static int read(String text) {                  // a box -> a rating
        // NumberFormatException if it is not a number
        int rating = Integer.parseInt(text);
        if (rating < 1 || rating > 5) {             // outside the stars
            throw new IllegalArgumentException("impossible rating: " + rating);  // I refuse
        }                                           // end of if
        return rating;                              // a real rating
    }                                               // end of read
}                                                   // end of class Cleaning
