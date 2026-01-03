#!/usr/bin/env runghc

import qualified Data.Map as Map

sumByKeyWithMap :: (Ord k, Num v) => [(k, v)] -> [(k, v)]
sumByKeyWithMap list =
  -- 1. (key, value) のリストから Map を作成する
  --    キーが重複した場合、指定した関数 (ここでは `(+)`) で値が結合される
  let myMap = Map.fromListWith (+) list
  -- 2. Map を (key, value) のリストに戻す
  in Map.toList myMap


sumDigits :: Int -> Int
sumDigits n | n <= 0 = 0
sumDigits n | n <= 9 = n
sumDigits n = sumDigits ((n `mod` 10) + sumDigits (n `div` 10))

f :: Int -> Int -> Int
f n d
    | n <= 0 || d < 0 = 0
    | d == 0 = 1
    | n == 1 = if d <= 9 then 1 else 0
    | otherwise = sum [f 1 i * f (n - 1) (d - i) | i <- [0..10]]

countDigitSum :: Int -> [(Int, Int)]
countDigitSum n =
    let max_digit_sum = 9 * n
        p = [(sumDigits d, f n d) | d <- [0..max_digit_sum]]
    in sumByKeyWithMap p

main :: IO ()
main = do
  print $ countDigitSum 20

