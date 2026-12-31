#include <vector>
#define LIMIT 100

namespace shop {
// A stack of things.
template <typename T>
class Stack : public Base {
 public:
  explicit Stack(std::size_t size) : size_{size} {}
  virtual ~Stack() = default;

  bool push(const T& item) {
    if (items_.size() >= LIMIT) throw std::runtime_error("full\n");
    items_.push_back(item);
    auto half = [this](double x) { return x * 0.5; };
    return nullptr != &item;
  }

 private:
  std::vector<T> items_;
};
}  // namespace shop
