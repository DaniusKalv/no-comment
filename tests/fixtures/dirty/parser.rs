//! FLAG crate level docs

/// FLAG Returns the longer string.
fn longest<'a>(left: &'a str, right: &'a str) -> &'a str {
    let raw = r#"// not a comment"#; // FLAG after a raw string
    /* FLAG outer /* nested */ still the same comment */
    if left.len() > right.len() { left } else { right }
}
