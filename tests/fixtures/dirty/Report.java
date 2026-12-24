package example;

/** FLAG A report.
 * It has a total.
 */
class Report {
    static final String QUERY = """
        // not a comment
        """; // FLAG after a text block
    int total; // FLAG the total
}
