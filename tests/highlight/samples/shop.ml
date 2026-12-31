(* what is for sale *)
open Printf

type item = { name : string; price : float }

exception Empty of string

let rec total rate = function
  | [] -> 0.0
  | item :: rest when item.price > 1.5 ->
      printf "%s is dear\n" item.name;
      item.price *. rate +. total rate rest
  | _ -> raise (Empty "none")
