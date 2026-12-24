// FLAG this module talks to the billing service

const retries = 3; // FLAG retry three times
const template = `// not a comment ${retries /* FLAG inside an interpolation */}`;

/** FLAG Charges the customer.
 * @param amount the amount
 */
export function charge(amount: number): number {
  // FLAG first line of a block
  // second line of the same block
  // third line of the same block
  const pattern = /\/\//; // FLAG after a regex
  // eslint-disable-next-line no-console
  console.log(pattern, template);
  return amount; /* FLAG trailing block */
}

export const view = (
  <div>
    {/* FLAG a JSX comment */}
    <span>text</span>
  </div>
);
