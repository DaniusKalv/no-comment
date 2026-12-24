/*
 * Copyright 2026 Example Authors
 */
package example;

class Report {
    static final String QUERY = """
        SELECT * FROM t -- // not a comment
        /* not a comment */
        """;
    static final char QUOTE = '"';

    // @formatter:off
    static final int[] TABLE = {1, 2,
                                3, 4};
    // @formatter:on
}
