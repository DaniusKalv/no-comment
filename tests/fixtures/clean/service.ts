// SPDX-License-Identifier: MIT
/// <reference types="node" />
/* @vitest-environment jsdom */

const docsUrl = "https://example.com/docs // not a comment";
const blockLookalike = '/* still a string */';
const template = `line one // inside a template
${[1, 2].map((n) => `nested ${n} /* nope */`).join("//")}
// also inside the template`;
const protocolPattern = /https?:\/\/[^/]+/;
const quotePattern = /["'`]/g;
const ratio = docsUrl.length / 2 / 3;

// eslint-disable-next-line @typescript-eslint/no-explicit-any -- the vendor type is wrong
export function parse(input: any): string {
  // @ts-expect-error upstream types miss this overload
  return template + input + blockLookalike + ratio + protocolPattern.source + quotePattern.source;
}

export const view = <a href="x">see http://example.com</a>;
