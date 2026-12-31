module Shop

open System

// what is for sale
type Item = { Name: string; Price: float }

(* the whole of it *)
let rec total rate items =
    match items with
    | [] -> 0.0
    | item :: rest ->
        printfn "%s is dear\n" item.Name
        item.Price * rate + total rate rest
