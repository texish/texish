type Props = { items: string[]; size?: number };

export const List = ({ items, size = 3 }: Props) => (
  <ul className="plain" tabIndex={size}>
    {items.map((item) => <li key={item}>Hello {item}</li>)}
  </ul>
);
