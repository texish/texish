export function List({ items }) {
  return (
    <ul className="plain" onClick={() => open(items)}>
      {/* one for each */}
      {items.map((item) => <Row key={item.id} size={3}>Hello {item.name}</Row>)}
    </ul>
  );
}
