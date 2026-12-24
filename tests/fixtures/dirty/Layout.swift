import Foundation

/// FLAG The layout.
struct Layout {
    let query = """
        // not a comment
        """ // FLAG after a multiline string
    /* FLAG outer /* nested */ same comment */
    // MARK: - FLAG navigation marks are prose
    let width = 1
}
