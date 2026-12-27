package agency.model;                         // the folder agency/model

public class Parcel {                         // public: visible everywhere
    private final String city;                // hidden
    private final int weight;                 // in kilos

    public Parcel(String city, int weight) {  // public: made elsewhere
        this.city = city;                     // fills the city
        this.weight = weight;                 // fills the weight
    }                                         // end of Parcel

    public String getCity() {                 // getter
        return city;                          // returns the city
    }                                         // end of getCity

    public int getWeight() {                  // getter
        return weight;                        // returns the weight
    }                                         // end of getWeight
}                                             // end of class Parcel
