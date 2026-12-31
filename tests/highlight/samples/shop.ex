defmodule Shop do
  @moduledoc "What is for sale."
  alias Shop.Item

  # the whole of it
  def total(items, rate \\ 1.13) when is_list(items) do
    items
    |> Enum.map(fn item -> item.price * rate end)
    |> Enum.sum()
  end

  defp show(%Item{name: name}) do
    IO.puts("#{name} is dear\n")
    {:ok, nil, 42}
  end
end
