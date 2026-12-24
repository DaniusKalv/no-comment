// SPDX-License-Identifier: Apache-2.0

const RAW: &str = r#"a "quoted" // string"#;
const BYTES: &[u8] = br"raw // bytes";
const QUOTE: char = '"';
const SLASH: char = '/';

fn longest<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() / 2 > right.len() / 2 { left } else { right }
}

fn first(bytes: &[u8]) -> u8 {
    // SAFETY: the caller checks that bytes is not empty
    unsafe { *bytes.get_unchecked(0) }
}
